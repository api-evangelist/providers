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
  checked: '2026-08-29'
  detail: Stay Alfred Inc. permanently closed on 20 May 2020 and the stayalfred.com host is no longer controlled by the company — every path, including /openapi.json and every /.well-known/ path, returns a Cloudflare 301 into a rotating set of unrelated third-party domains, while api./developer./docs./app.stayalfred.com are all NXDOMAIN and no GitHub organization or package-registry namespace ever existed.
  evidence:
  - status: 301
    url: https://www.stayalfred.com/
  - status: 301
    url: https://www.stayalfred.com/openapi.json
  - status: 301
    url: https://www.stayalfred.com/.well-known/agent-card.json
  - status: 301
    url: https://www.stayalfred.com/.well-known/security.txt
  - status: 200
    url: https://www.stayalfred.com/robots.txt
  - status: 404
    url: https://api.github.com/orgs/stayalfred
  - status: 404
    url: https://registry.npmjs.org/stayalfred
  - status: 403
    url: https://forgeglobal.com/stay-alfred_stock/
  reason: defunct
  state: none
created: '2026-08-29'
description: 'Stay Alfred Inc. was a Spokane, Washington short-term-rental and hospitality operator that pioneered the "travel apartment" — full apartments in walkable downtown cores, leased in bulk from multifamily building owners and operated with hotel-style consistency, cleaning and guest support. Founded in 2011 by Jordan Allen, who was named EY Entrepreneur Of The Year for the Pacific Northwest in 2019, the company grew to roughly 2,000-2,500 units across 28 to 33 U.S. markets including Denver, San Diego, Miami, New Orleans and Nashville, hosted around half a million guests, and employed more than 230 people. It raised approximately $62M in total venture funding, headlined by a $47M Series B in October 2018 led by Chicago real-estate technology fund Nine Four Ventures. Distribution ran through its own consumer booking site and the major online travel agencies, so Stay Alfred was an API CONSUMER rather than an API publisher; it never operated a developer program, public API, SDK, webhook
  catalog or machine-readable specification. COVID-19 ended it: the company closed every property nationwide from 1 April 2020, a rescue funding round was withdrawn at the last minute, and on 20 May 2020 Stay Alfred announced it would close permanently, winding down through mid-2020 while it had been on track for roughly $100M in revenue that year. The stayalfred.com domain is still on its original 2013 registration but is no longer controlled by the company: it is privacy-shielded, Cloudflare-hosted, and every path now 301-redirects into a rotating chain of unrelated third-party sites. This profile is retained as a historical record; there is no API surface to enrich.'
layout: provider
modified: '2026-08-29'
name: Stay Alfred
nav: Providers
network: true
overview: Stay Alfred is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Defunct, Travel, Hospitality, and Lodging.
random_paper: 36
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
slug: stay-alfred
tags:
- Company
- Defunct
- Travel
- Hospitality
- Lodging
- Short-Term Rental
- Vacation Rentals
- Corporate Housing
- Accommodation
- Real Estate
- Consumer
---
