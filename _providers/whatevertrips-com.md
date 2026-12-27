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
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 4.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for WhateverTrips flight planning service. Documentation not publicly available.
  name: WhateverTrips API
  slug: whatevertrips-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/whatevertrips-com/mcp/whatevertrips-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/whatevertrips-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/whatevertrips-com/hosts/whatevertrips-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/whatevertrips-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/whatevertrips-com/security/whatevertrips-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/whatevertrips-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://whatevertrips.com/
- group: docs
  title: ''
  type: Documentation
  url: https://whatevertrips.com/en/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://whatevertrips.com/en/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://whatevertrips.com/en/trip-planner
coverage:
  checked: '2026-11-28'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI spec is available.
  evidence:
  - status: 200
    url: https://whatevertrips.com/en
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-28'
description: WhateverTrips is a small independent project that helps users plan multi‑city trips across Europe using cheap one‑way flights. It aggregates flight prices directly from airline websites such as Ryanair, easyJet and Wizz Air, updating them regularly. The service does not sell tickets or charge fees; users book directly with airlines. It provides a trip planner, price transparency, and a privacy‑focused experience without user accounts or advertising.
layout: provider
mcp_servers:
- description: Remote MCP server at api.whatevertrips.com.
  name: WhateverTrips MCP Server
  slug: whatevertrips-com-mcp-yml
modified: '2026-11-28'
name: WhateverTrips
nav: Providers
network: true
overview: 'WhateverTrips is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Flights, Trip Planner, Multi‑city, and Open Source.


  WhateverTrips'' developer surface includes documentation, getting-started guide, and 5 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 15.1
      score: 3.7
      weight: 0.15
    base: 11.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.84
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 56.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: WhateverTrips Domain Security
  slug: whatevertrips-com-domain-security
  summary_line: TLSv1.3
slug: whatevertrips-com
tags:
- Travel
- Flights
- Trip Planner
- Multi‑city
- Open Source
website: https://whatevertrips.com/
---
