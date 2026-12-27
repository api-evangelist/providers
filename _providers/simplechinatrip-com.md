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
  score: 4.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Guides for travelers provided by Simple China Trip.
  name: Simple China Trip Guides API
  slug: simple-china-trip-guides-api
artifact_total: 3
common:
- group: operate
  href: https://artifacts.apis.io/simplechinatrip-com/changelog/simplechinatrip-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/simplechinatrip-com-changelog.yml
- group: agent
  href: https://artifacts.apis.io/simplechinatrip-com/llms/simplechinatrip-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/simplechinatrip-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/simplechinatrip-com/mcp/simplechinatrip-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/simplechinatrip-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/simplechinatrip-com/hosts/simplechinatrip-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/simplechinatrip-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/simplechinatrip-com/vendors/simplechinatrip-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/simplechinatrip-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://simplechinatrip.com/privacy/
- group: docs
  title: ''
  type: Documentation
  url: https://simplechinatrip.com/guides/
- group: operate
  title: ''
  type: ChangeLog
  url: https://simplechinatrip.com/changelog/
- group: auth
  href: https://artifacts.apis.io/simplechinatrip-com/security/simplechinatrip-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simplechinatrip-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://simplechinatrip.com/
coverage:
  checked: '2026-11-24'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract discovered despite public documentation pages.
  evidence:
  - status: 0
    url: https://api.simplechinatrip.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: 'simplechinatrip-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://simplechinatrip.com/img/brand/og-default.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at simplechinatrip.com.
  name: Simple China Trip MCP Server
  slug: simplechinatrip-com-mcp-yml
modified: '2026-11-24'
name: Simple China Trip
nav: Providers
network: true
overview: 'Simple China Trip is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Travel Guides, Attraction Booking, China, and Foreign Visitors.


  Simple China Trip''s developer surface includes changelog, documentation, and 8 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 15.1
      score: 3.7
      weight: 0.15
    base: 10.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.71
  coverage:
    artifact_dirs: 9
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 50.0
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.7
  provenance:
    mcp: first-party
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
  name: Simple China Trip Domain Security
  slug: simplechinatrip-com-domain-security
  summary_line: TLSv1.3
slug: simplechinatrip-com
tags:
- Travel Guides
- Attraction Booking
- China
- Foreign Visitors
website: https://simplechinatrip.com/
---
