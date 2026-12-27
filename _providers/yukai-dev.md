---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: open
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 15.7
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: Read-only Streamable HTTP MCP server, no authentication required, for looking up garbage and recycling truck stops, keyword search and route schedules across Taiwan's 22 cities and counties (tools doc
  name: Taiwan Garbage Truck Map MCP Server
  slug: taiwan-garbage-truck-map-mcp-server
- description: 'GET /live/new-taipei and /live/taichung return JSON { city, fetchedAt, trucks: [{ car, key, lng, lat, time, location? }] } from each city''s official GPS open data; only trucks that reported in the las'
  name: Taiwan Garbage Truck Map Live Truck Positions
  slug: live-truck-positions
- description: 'GET /v1/community/<city> returns JSON { stops: [...], places: [...] } of visitor-reported, hand-reviewed stop and drop-off place details, released under CC0.'
  name: Taiwan Garbage Truck Map Community Reports
  slug: community-reports
- description: Trimmed open-data JSON files of per-city collection points (e.g. trash-collection-points.json, new-taipei-trash-collection-points.json), Taipei street bins and drop-off sites, plus per-city route mani
  name: Taiwan Garbage Truck Map Open Data Files
  slug: open-data-files
artifact_total: 9
common:
- group: operate
  href: https://artifacts.apis.io/yukai-dev/rate-limits/yukai-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/yukai-dev-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/yukai-dev/conventions/yukai-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/yukai-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/yukai-dev/authentication/yukai-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/yukai-dev-authentication.yml
- group: operate
  href: https://artifacts.apis.io/yukai-dev/lifecycle/yukai-dev-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/yukai-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/yukai-dev/lifecycle/yukai-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/yukai-dev-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/yukai-dev/llms/yukai-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/yukai-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/yukai-dev/mcp/yukai-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/yukai-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/yukai-dev/well-known/yukai-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/yukai-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/yukai-dev/hosts/yukai-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/yukai-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/yukai-dev/vendors/yukai-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/yukai-dev-vendors.yml
- group: auth
  href: https://artifacts.apis.io/yukai-dev/security/yukai-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yukai-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://garbage.yukai.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://garbage.yukai.dev/llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Yukaii
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/Yukaii/taiwan-garbage-truck-map
- group: operate
  title: ''
  type: Support
  url: https://github.com/Yukaii/taiwan-garbage-truck-map/issues
- group: company
  title: ''
  type: Blog
  url: https://yukai.dev/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://garbage.yukai.dev/privacy/
created: '2026-12-24'
description: 'Taiwan Garbage Truck Map (垃圾車地圖, garbage.yukai.dev) is an open-source, MIT-licensed interactive map and open dataset of garbage and recycling truck stops, routes and arrival times across Taiwan''s cities and counties, built by developer Yukai Huang (GitHub: Yukaii). It shows official live truck GPS positions for New Taipei and Taichung and schedule-based estimates elsewhere, ships as an installable PWA with no app download, publishes trimmed open-data JSON files and a community-report feed, and offers a read-only, unauthenticated Streamable HTTP MCP server so AI assistants can look up nearby stops, search points and fetch route schedules. Data is drawn from local government open data and the Ministry of Environment route portal.'
image: https://garbage.yukai.dev/icons/apple-touch-icon.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.garbage.yukai.dev; 7 tools listed.
  name: Taiwan Garbage Truck Map MCP Server
  slug: dev-yukai-taiwan-garbage-truck-map
modified: '2026-12-24'
name: Taiwan Garbage Truck Map
nav: Providers
network: true
overview: 'Taiwan Garbage Truck Map is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Taiwan, Garbage Collection, Recycling, and Open Data.


  Taiwan Garbage Truck Map''s developer surface includes authentication, documentation, support, engineering blog, and 14 more developer resources.'
plans:
- name: Taiwan Garbage Truck Map Plans Pricing
  plan_count: 0
  slug: yukai-dev-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 1
  name: Taiwan Garbage Truck Map Rate Limits
  slug: yukai-dev-rate-limits
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 13.3
      score: 10.4
      weight: 0.15
    base: 19.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.88
  coverage:
    artifact_dirs: 15
    catalog_earned: 48.0
    catalog_earned_first_party: 8.0
    catalog_gap: 67.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 80.0
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 10.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Taiwan Garbage Truck Map Authentication
  slug: yukai-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Taiwan Garbage Truck Map Domain Security
  slug: yukai-dev-domain-security
  summary_line: TLSv1.3 · DMARC
slug: yukai-dev
tags:
- Company
- Taiwan
- Garbage Collection
- Recycling
- Open Data
- Maps
- MCP
- Municipal Services
- Open Source
website: https://garbage.yukai.dev/
---
