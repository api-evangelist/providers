---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
  score: 3.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Ranger provides campsite data aggregation via its public service. No public machine‑readable API contract was found; the site offers a pricing page and blog but no OpenAPI or other spec.
  name: Ranger API
  slug: ranger-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/try-ranger-com/plans/try-ranger-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/try-ranger-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/try-ranger-com/llms/try-ranger-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/try-ranger-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/try-ranger-com/mcp/try-ranger-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/try-ranger-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/try-ranger-com/hosts/try-ranger-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/try-ranger-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/try-ranger-com/vendors/try-ranger-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/try-ranger-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.try-ranger.com/login
- group: auth
  href: https://artifacts.apis.io/try-ranger-com/security/try-ranger-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/try-ranger-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://try-ranger.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.try-ranger.com/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.try-ranger.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.try-ranger.com/terms
- group: company
  title: ''
  type: Blog
  url: https://www.try-ranger.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.try-ranger.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.try-ranger.com/contact
coverage:
  checked: '2026-11-27'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec was discovered despite probing known hosts and documentation pages.
  evidence:
  - status: 0
    url: https://api.try-ranger.com/openapi.json
  - status: 0
    url: https://api.try-ranger.com/swagger.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: Ranger is a campsite planning service that aggregates public data from sources like Recreation.gov, National Park Service, USGS, NOAA, and OpenStreetMap to help users find available campgrounds across the United States. It provides alerts for campsite openings, trip itineraries, and safety scores based on weather, wildfire, and air quality data. The platform is free to search and offers a paid Pro tier for additional features. Ranger operates in beta and is built in the open, emphasizing transparency and data provenance.
image: https://www.try-ranger.com/static/og-card.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.try-ranger.com.
  name: Ranger MCP Server
  slug: try-ranger-com-mcp-yml
modified: '2026-11-27'
name: Ranger
nav: Providers
network: true
overview: 'Ranger is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Camping, Outdoors, Travel, Data Aggregation, and Alerts.


  Ranger''s developer surface includes documentation, engineering blog, pricing, support, and 10 more developer resources.'
plans:
- name: Ranger Plans Pricing
  plan_count: 3
  slug: try-ranger-com-plans-pricing
random_paper: 39
score:
  band: emerging
  composite: 21.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 22.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.61
  coverage:
    artifact_dirs: 15
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 66.7
    operational_transparency: 0.0
  previous_composite: 21.6
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ranger Domain Security
  slug: try-ranger-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: try-ranger-com
tags:
- Camping
- Outdoors
- Travel
- Data Aggregation
- Alerts
website: https://try-ranger.com/
---
