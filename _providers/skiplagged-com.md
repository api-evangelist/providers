---
access_model:
  confidence: high
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 16.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Free, no-sign-in remote MCP server (Streamable HTTP) for searching Skiplagged. Its read-only tools search flights (including hidden-city fares), flexible destinations, one-way and round-trip fare cale
  name: Skiplagged MCP Server
  slug: skiplagged-mcp-server
artifact_total: 29
common:
- group: operate
  href: https://artifacts.apis.io/skiplagged-com/rate-limits/skiplagged-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/skiplagged-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/skiplagged-com/plans/skiplagged-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/skiplagged-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/skiplagged-com/conventions/skiplagged-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/skiplagged-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/skiplagged-com/authentication/skiplagged-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/skiplagged-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/skiplagged-com/conformance/skiplagged-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/skiplagged-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/skiplagged-com/llms/skiplagged-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skiplagged-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/skiplagged-com/mcp/skiplagged-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/skiplagged-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/skiplagged-com/well-known/skiplagged-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/skiplagged-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/skiplagged-com/hosts/skiplagged-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/skiplagged-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/skiplagged-com/integrations/skiplagged-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/skiplagged-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/skiplagged-com/vendors/skiplagged-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/skiplagged-com-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/skiplagged
- group: auth
  href: https://artifacts.apis.io/skiplagged-com/security/skiplagged-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skiplagged-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://skiplagged.com/
- group: docs
  title: ''
  type: Documentation
  url: https://skiplagged.com/ai-travel
- group: agent
  title: ''
  type: LLMsTxt
  url: https://skiplagged.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://skiplagged.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://support.skiplagged.com/hc/en-us
- group: company
  title: ''
  type: Newsroom
  url: https://skiplagged.com/press
- group: company
  title: ''
  type: About
  url: https://skiplagged.com/about
- group: commercial
  title: ''
  type: TermsOfService
  url: https://skiplagged.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://skiplagged.com/privacy
- group: other
  title: ''
  type: X
  url: https://x.com/skiplagged
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/skiplagged
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/skiplagged
created: '2026-11-30'
description: Skiplagged is a travel search and booking site, live since 2013 on the web and as iOS and Android apps, for cheap flights, stays (hotels) and rental cars. It is best known for Skiplagging, or hidden-city ticketing, where a traveler books an itinerary with a layover in the city they actually want to reach. Skiplagged publishes an llms.txt, a browser guide for agents, and a free, no-sign-in remote MCP server (mcp.skiplagged.com/mcp) with read-only tools for flight, flexible-destination, fare-calendar, stay, rental car, help center and airport-code search.
image: https://skiplagged.com/og/landing/flights.jpg
json_schemas:
- name: Skiplagged Com Mcp Tools List
  property_count: 0
  slug: skiplagged-com-mcp-tools-list
- name: Skiplagged Com Sk Award Search Input
  property_count: 18
  slug: skiplagged-com-sk-award-search-input
- name: Skiplagged Com Sk Award Search Output
  property_count: 7
  slug: skiplagged-com-sk-award-search-output
- name: Skiplagged Com Sk Cars Search Input
  property_count: 8
  slug: skiplagged-com-sk-cars-search-input
- name: Skiplagged Com Sk Cars Search Output
  property_count: 3
  slug: skiplagged-com-sk-cars-search-output
- name: Skiplagged Com Sk Destinations Anywhere Input
  property_count: 9
  slug: skiplagged-com-sk-destinations-anywhere-input
- name: Skiplagged Com Sk Destinations Anywhere Output
  property_count: 4
  slug: skiplagged-com-sk-destinations-anywhere-output
- name: Skiplagged Com Sk Faq Search Input
  property_count: 2
  slug: skiplagged-com-sk-faq-search-input
- name: Skiplagged Com Sk Faq Search Output
  property_count: 1
  slug: skiplagged-com-sk-faq-search-output
- name: Skiplagged Com Sk Flex Departure Calendar Input
  property_count: 10
  slug: skiplagged-com-sk-flex-departure-calendar-input
- name: Skiplagged Com Sk Flex Departure Calendar Output
  property_count: 7
  slug: skiplagged-com-sk-flex-departure-calendar-output
- name: Skiplagged Com Sk Flex Return Calendar Input
  property_count: 10
  slug: skiplagged-com-sk-flex-return-calendar-input
- name: Skiplagged Com Sk Flex Return Calendar Output
  property_count: 7
  slug: skiplagged-com-sk-flex-return-calendar-output
- name: Skiplagged Com Sk Flights Search Input
  property_count: 29
  slug: skiplagged-com-sk-flights-search-input
- name: Skiplagged Com Sk Flights Search Output
  property_count: 4
  slug: skiplagged-com-sk-flights-search-output
- name: Skiplagged Com Sk Hotel Details Input
  property_count: 8
  slug: skiplagged-com-sk-hotel-details-input
- name: Skiplagged Com Sk Hotel Details Output
  property_count: 24
  slug: skiplagged-com-sk-hotel-details-output
- name: Skiplagged Com Sk Hotels Search Input
  property_count: 10
  slug: skiplagged-com-sk-hotels-search-input
- name: Skiplagged Com Sk Hotels Search Output
  property_count: 4
  slug: skiplagged-com-sk-hotels-search-output
- name: Skiplagged Com Sk Resolve Iata Input
  property_count: 1
  slug: skiplagged-com-sk-resolve-iata-input
- name: Skiplagged Com Sk Resolve Iata Output
  property_count: 1
  slug: skiplagged-com-sk-resolve-iata-output
- name: Skiplagged Com Sk Resolve Location Input
  property_count: 0
  slug: skiplagged-com-sk-resolve-location-input
- name: Skiplagged Com Sk Resolve Location Output
  property_count: 3
  slug: skiplagged-com-sk-resolve-location-output
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.skiplagged.com over streamable HTTP; 11 tools listed.
  name: Skiplagged MCP Server
  slug: com-skiplagged-mcp
modified: '2026-11-30'
name: Skiplagged
nav: Providers
network: true
overview: 'Skiplagged is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Travel, Flights, Hotels, and Car Rentals.


  Skiplagged''s developer surface includes authentication, documentation, engineering blog, support, and 21 more developer resources.'
plans:
- name: Skiplagged Plans Pricing
  plan_count: 1
  slug: skiplagged-com-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 4
  name: Skiplagged Rate Limits
  slug: skiplagged-com-rate-limits
score:
  band: thin
  composite: 29.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 28.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.42
  coverage:
    artifact_dirs: 16
    catalog_earned: 62.4
    catalog_earned_first_party: 20.0
    catalog_gap: 52.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 8.6
    developer_ergonomics: 27.9
    discoverability: 76.7
    operational_transparency: 33.3
  previous_composite: 29.4
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Skiplagged Authentication
  slug: skiplagged-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Skiplagged Domain Security
  slug: skiplagged-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: skiplagged-com
tags:
- Company
- Travel
- Flights
- Hotels
- Car Rentals
- Hidden City Ticketing
- MCP
- Consumer
website: https://skiplagged.com/
---
