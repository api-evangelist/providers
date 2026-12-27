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
api_count: 1
apis:
- description: JSON IP and GeoIP REST API providing IP address lookup and geolocation data.
  name: Telize API
  slug: telize-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/telize-com/hosts/telize-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/telize-com-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.telize.com/categories/news/
- group: auth
  href: https://artifacts.apis.io/telize-com/security/telize-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/telize-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.telize.com/
coverage:
  checked: '2026-12-15'
  detail: API documentation is rendered via JavaScript and no machine‑readable OpenAPI spec is available.
  evidence:
  - status: 200
    url: https://www.telize.com/#api-endpoints
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-15'
description: Telize provides a JSON IP and GeoIP REST API that returns a visitor's IP address and location information in JSON, JSONP, or plain text. The service offers endpoints for retrieving the IP, IP in JSON, and geolocation data for any IP address, supporting CORS and JSONP. It is available as a public API (shut down in 2015) and via paid plans or self‑hosted instances.
layout: provider
modified: '2026-12-15'
name: Telize
nav: Providers
network: true
overview: Telize is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include IP, GeoIP, REST API, JSON, and CORS.
random_paper: 17
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.63
      facet: regulatory
      mean: 15.1
      score: 4.2
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.91
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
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
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Telize Domain Security
  slug: telize-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: telize-com
tags:
- IP
- GeoIP
- REST API
- JSON
- CORS
- JSONP
- Paid Plans
website: https://www.telize.com/
---
