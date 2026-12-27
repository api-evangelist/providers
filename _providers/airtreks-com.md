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
  band: agent-aware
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://mcp.airtreks.com
  baseurl_source: declared
  description: Multi-stop flight API for planning and pricing complex itineraries.
  name: AirTreks Routing API
  slug: airtreks-routing-api
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/airtreks-com/conformance/airtreks-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/airtreks-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/airtreks-com/llms/airtreks-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/airtreks-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/airtreks-com/mcp/airtreks-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/airtreks-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/airtreks-com/hosts/airtreks-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/airtreks-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/airtreks-com/vendors/airtreks-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/airtreks-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://airtreks.com/about/privacy
- group: other
  title: ''
  type: Leadership
  url: https://airtreks.com/about/team/marin-voth
- group: company
  title: ''
  type: Blog
  url: https://airtreks.com/blog
- group: auth
  href: https://artifacts.apis.io/airtreks-com/security/airtreks-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/airtreks-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://airtreks.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://airtreks.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://mcp.airtreks.com/openapi.json
- group: other
  href: https://artifacts.apis.io/airtreks-com/privacy/airtreks-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/airtreks-com-privacy-policy.yml
created: '2026-11-01'
description: AirTreks, founded in 1987, specializes in designing and booking round‑the‑world and multi‑stop airline tickets that many major search engines cannot price. Leveraging a proprietary TripPlanner, they combine routes across airline alliances to create cost‑effective itineraries for travelers covering up to 35 stops across all continents. With over 100,000 travelers booked and 38+ years in business, AirTreks offers personalized service, handling complex itineraries, payment options, and travel support.
image: https://airtreks.com/og-default.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.airtreks.com.
  name: AirTreks MCP Server
  slug: airtreks-com-mcp-yml
modified: '2026-11-01'
name: AirTreks
nav: Providers
network: true
overview: 'AirTreks is listed with 1 API on the [APIs.io](https://apis.io/) network: Routing API. Tagged areas include Travel, Aviation, Booking, Multi-Stop, and Round-the-World.


  AirTreks'' developer surface includes engineering blog, API reference, and 11 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 25.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 15.1
      score: 11.7
      weight: 0.15
    base: 25.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.13
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 4.5
    contract_quality: 44.6
    developer_ergonomics: 18.6
    discoverability: 76.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/airtreks-com/airtreks-com-2026-12-08T092417.png
security:
- kind: domain-security
  name: AirTreks Domain Security
  slug: airtreks-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: airtreks-com
tags:
- Travel
- Aviation
- Booking
- Multi-Stop
- Round-the-World
website: https://airtreks.com/
---
