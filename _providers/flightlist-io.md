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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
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
  score: 4.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote streamable-HTTP MCP server (registry name io.flightlist/flightlist) that lets AI assistants look up airports, cities, countries and regions, run live searches for the cheapest flights across a '
  name: FlightList MCP Server
  slug: flightlist-mcp-server
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/flightlist-io/mcp/flightlist-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/flightlist-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/flightlist-io/hosts/flightlist-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/flightlist-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/flightlist-io/vendors/flightlist-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/flightlist-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/flightlist-io/security/flightlist-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flightlist-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.flightlist.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.flightlist.io/documentation/
- group: company
  title: ''
  type: Blog
  url: https://www.flightlist.io/blog/
- group: company
  title: ''
  type: Newsroom
  url: https://www.flightlist.io/press/
- group: operate
  title: ''
  type: Support
  url: https://www.flightlist.io/contact/
- group: company
  title: ''
  type: About
  url: https://www.flightlist.io/about/
- group: start
  title: ''
  type: Login
  url: https://www.flightlist.io/login/?next=/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.flightlist.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.flightlist.io/privacy/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/flightlistio/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/flightlistio
created: '2026-12-25'
description: FlightList is a consumer flight search site at flightlist.io, founded by Hans Desjarlais, that finds the cheapest flights across a whole range of departure and return dates rather than a single day. Travelers can search from and to airports, cities, countries, regions or anywhere, filter by stops, budget, duration, layover and length of stay, and set price alerts and bookmarks. FlightList also publishes a remote MCP server (listed in the official MCP registry as io.flightlist/flightlist) so AI assistants can query cheapest flights across date ranges.
examples:
- key_count: 3
  name: FlightList Mcp Tools List
  slug: flightlist-io-mcp-tools-list
image: https://www.flightlist.io/favicon.ico
json_schemas:
- name: route_facts
  property_count: 3
  slug: flightlist-io-route-facts-input
- name: search_flights
  property_count: 22
  slug: flightlist-io-search-flights-input
- name: search_locations
  property_count: 2
  slug: flightlist-io-search-locations-input
layout: provider
mcp_servers:
- description: Remote MCP server at www.flightlist.io; 3 tools listed.
  name: FlightList MCP Server
  slug: flightlist-mcp-server
modified: '2026-12-25'
name: FlightList
nav: Providers
network: true
overview: 'FlightList is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Travel, Flights, Flight Search, and Airfare.


  FlightList''s developer surface includes documentation, engineering blog, support, and 12 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 20.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.24
      facet: regulatory
      mean: 17.9
      score: 9.6
      weight: 0.15
    base: 21.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.08
  coverage:
    artifact_dirs: 10
    catalog_earned: 46.0
    catalog_earned_first_party: 0.0
    catalog_gap: 69.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 22.1
    developer_ergonomics: 16.3
    discoverability: 70.0
    operational_transparency: 0.0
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
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: FlightList Domain Security
  slug: flightlist-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: flightlist-io
tags:
- Company
- Travel
- Flights
- Flight Search
- Airfare
- Cheap Flights
- MCP
- AI Assistant
website: https://www.flightlist.io/
---
