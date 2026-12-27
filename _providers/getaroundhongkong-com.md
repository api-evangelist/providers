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
    consent_identity: signal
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 3.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/getaroundhongkong-com/llms/getaroundhongkong-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getaroundhongkong-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/getaroundhongkong-com/well-known/getaroundhongkong-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getaroundhongkong-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/getaroundhongkong-com/hosts/getaroundhongkong-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getaroundhongkong-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/getaroundhongkong-com/security/getaroundhongkong-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getaroundhongkong-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getaroundhongkong.com/
coverage:
  checked: '2026-11-09'
  detail: No public API contract could be retrieved; the MCP endpoint returned 406 requiring text/event-stream.
  evidence:
  - status: 406
    url: https://getaroundhongkong.com/mcp
  reason: no-developer-program
  state: none
created: '2026-11-09'
description: Get Around Hong Kong provides an integrated transit planning service for Hong Kong, combining MTR, bus, minibus, tram and ferry schedules. Users can view live arrival times, fares, and plan routes across the city, including airport and tourist destinations. The platform offers real‑time updates, route guides, and border crossing information, aiming to simplify public transport navigation for residents and visitors alike.
image: https://getaroundhongkong.com/opengraph-image
layout: provider
modified: '2026-11-09'
name: Get Around Hong Kong
nav: Providers
network: true
overview: Get Around Hong Kong is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Transportation, Transit, Hong Kong, Public Transport, and Travel.
random_paper: 32
score:
  band: minimal
  composite: 3.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.77
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 3.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getaroundhongkong-com/getaroundhongkong-com-2026-12-08T212011.png
security:
- kind: domain-security
  name: Get Around Hong Kong Domain Security
  slug: getaroundhongkong-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: getaroundhongkong-com
tags:
- Transportation
- Transit
- Hong Kong
- Public Transport
- Travel
website: https://getaroundhongkong.com/
---
