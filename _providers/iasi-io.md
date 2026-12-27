---
access_model:
  confidence: medium
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - authentication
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Hosted remote Model Context Protocol server (Streamable HTTP, no auth) listed in the official MCP registry as io.iasi/mcp. It exposes 12 tools over public iasi.io data. An anonymous tools/list on 2026
  name: IașiMCP
  slug: iasimcp
- description: 'Public read-only JSON files behind the iasi.io pages, documented in the Data section of iasi.io/llms.txt ("All return JSON and need no auth"): flights (/zboruri/flights.json), airport METAR (/metar), '
  name: iasi.io Data Endpoints
  slug: data-endpoints
artifact_total: 30
common:
- group: commercial
  href: https://artifacts.apis.io/iasi-io/plans/iasi-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/iasi-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/iasi-io/conventions/iasi-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/iasi-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/iasi-io/authentication/iasi-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/iasi-io-authentication.yml
- group: operate
  href: https://artifacts.apis.io/iasi-io/lifecycle/iasi-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/iasi-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/iasi-io/lifecycle/iasi-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/iasi-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/iasi-io/conformance/iasi-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/iasi-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/iasi-io/llms/iasi-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/iasi-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/iasi-io/mcp/iasi-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/iasi-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/iasi-io/hosts/iasi-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/iasi-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/iasi-io/vendors/iasi-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/iasi-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/iasi-io/security/iasi-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iasi-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://iasi.io/
- group: docs
  title: ''
  type: Documentation
  url: https://iasi.io/mcp/
- group: operate
  title: ''
  type: Support
  url: https://iasi.io/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://iasi.io/privacy/
- group: commercial
  title: ''
  type: License
  url: https://iasi.io/data-license/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://iasi.io/llms.txt
- group: other
  title: ''
  type: TikTok
  url: https://www.tiktok.com/@iasi.io
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/iasi.io
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 403
    url: https://iasi.io/mcp
  - status: 200
    url: https://iasi.io/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-25'
description: 'iasi.io ("Iași, descifrat" / Iași, decoded) is a Romanian civic data layer for the city of Iași, served as fast no-login web pages and through IașiMCP, a remote Model Context Protocol server (Streamable HTTP at mcp.iasi.io, listed in the official MCP registry as io.iasi/mcp). It exposes public local data to AI assistants: Iași Airport arrivals and departures, city events, daily lunch menus, restaurant picks, workspaces, air quality, public-sector job openings, museums and the city''s history on today''s date. Its compiled data is licensed under CC BY 4.0.'
examples:
- key_count: 1
  name: iasi.io Data Angajari La Stat Jobs Response
  slug: iasi-io-data-angajari-la-stat-jobs-response
- key_count: 6
  name: iasi.io Data Aq Response
  slug: iasi-io-data-aq-response
- key_count: 3
  name: iasi.io Data Avizier Events Response
  slug: iasi-io-data-avizier-events-response
- key_count: 11
  name: iasi.io Data Calitatea Aerului Stats Response
  slug: iasi-io-data-calitatea-aerului-stats-response
- key_count: 3
  name: iasi.io Data Istoria Zilei Days 12 06 Response
  slug: iasi-io-data-istoria-zilei-days-12-06-response
- key_count: 3
  name: iasi.io Data Meniul Zilei Menus Response
  slug: iasi-io-data-meniul-zilei-menus-response
- key_count: 14
  name: iasi.io Data Metar Response
  slug: iasi-io-data-metar-response
- key_count: 6
  name: iasi.io Data Polen Response
  slug: iasi-io-data-polen-response
- key_count: 6
  name: iasi.io Data Zboruri Flights Response
  slug: iasi-io-data-zboruri-flights-response
- key_count: 3
  name: iasi.io Mcp Initialize Response
  slug: iasi-io-mcp-initialize-response
- key_count: 3
  name: iasi.io Mcp Tools List Response
  slug: iasi-io-mcp-tools-list-response
image: https://iasi.io/og-image.png
json_schemas:
- name: ask_iasi input
  property_count: 2
  slug: iasi-io-mcp-ask-iasi-input
- name: find_daily_menus input
  property_count: 7
  slug: iasi-io-mcp-find-daily-menus-input
- name: find_events input
  property_count: 8
  slug: iasi-io-mcp-find-events-input
- name: find_museums input
  property_count: 7
  slug: iasi-io-mcp-find-museums-input
- name: find_public_jobs input
  property_count: 4
  slug: iasi-io-mcp-find-public-jobs-input
- name: find_workspaces input
  property_count: 4
  slug: iasi-io-mcp-find-workspaces-input
- name: get_air_quality input
  property_count: 0
  slug: iasi-io-mcp-get-air-quality-input
- name: get_airport_weather input
  property_count: 0
  slug: iasi-io-mcp-get-airport-weather-input
- name: get_day_in_history input
  property_count: 1
  slug: iasi-io-mcp-get-day-in-history-input
- name: get_flight_stats input
  property_count: 1
  slug: iasi-io-mcp-get-flight-stats-input
- name: recommend_restaurants input
  property_count: 6
  slug: iasi-io-mcp-recommend-restaurants-input
- name: search_flights input
  property_count: 8
  slug: iasi-io-mcp-search-flights-input
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.iasi.io over streamable HTTP; 12 tools listed.
  name: IașiMCP
  slug: iasi-mcp
modified: '2026-12-25'
name: iasi.io
nav: Providers
network: true
overview: 'iasi.io is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, Open Data, Civic Data, and Romania.


  iasi.io''s developer surface includes authentication, documentation, support, and 16 more developer resources.'
plans:
- name: iasi.io Plans Pricing
  plan_count: 1
  slug: iasi-io-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: iasi.io Rate Limits
  slug: iasi-io-rate-limits
score:
  band: emerging
  composite: 21.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.42
      facet: regulatory
      mean: 13.3
      score: 16.1
      weight: 0.15
    base: 20.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.25
  coverage:
    artifact_dirs: 17
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: iasi.io Authentication
  slug: iasi-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: iasi.io Domain Security
  slug: iasi-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: iasi-io
tags:
- Company
- MCP
- Open Data
- Civic Data
- Romania
- Local Information
- Flights
- Air Quality
website: https://iasi.io/
---
