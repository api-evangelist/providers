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
- description: Public API documentation is not available; the service provides a web platform for arranging dinner events. No machine‑readable contract was found.
  name: The Dinner Table Club API
  slug: the-dinner-table-club-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/thedinnertable-club/llms/thedinnertable-club-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thedinnertable-club-llms.txt
- group: agent
  href: https://artifacts.apis.io/thedinnertable-club/mcp/thedinnertable-club-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/thedinnertable-club-mcp.yml
- group: other
  href: https://artifacts.apis.io/thedinnertable-club/hosts/thedinnertable-club-hosts.yml
  title: ''
  type: Hosts
  url: hosts/thedinnertable-club-hosts.yml
- group: other
  href: https://artifacts.apis.io/thedinnertable-club/vendors/thedinnertable-club-vendors.yml
  title: ''
  type: Vendors
  url: vendors/thedinnertable-club-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.thedinnertable.club/press
- group: docs
  title: ''
  type: Documentation
  url: https://www.thedinnertable.club/guides
- group: auth
  href: https://artifacts.apis.io/thedinnertable-club/security/thedinnertable-club-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thedinnertable-club-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thedinnertable.club/
- group: company
  title: ''
  type: About
  url: https://www.thedinnertable.club/about
- group: operate
  title: ''
  type: Contact
  url: https://www.thedinnertable.club/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.thedinnertable.club/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.thedinnertable.club/terms-of-service
coverage:
  checked: '2026-11-26'
  detail: Public documentation pages exist but no OpenAPI, GraphQL, AsyncAPI, or other machine‑readable contract is published.
  evidence:
  - status: 200
    url: https://www.thedinnertable.club/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: The Dinner Table Club curates social dinner events in major US cities, bringing together strangers for multi‑course meals to foster new friendships. Founded by Tyler Tep, the club operates in New York, Washington DC, Los Angeles, Miami and San Francisco, offering curated dining experiences, a hosts handbook, and a community platform for members to connect and share stories.
image: https://www.thedinnertable.club/og/default.jpg?v=3
layout: provider
mcp_servers:
- description: Remote MCP server at www.thedinnertable.club.
  name: The Dinner Table Club MCP Server
  slug: thedinnertable-club-mcp-yml
modified: '2026-11-25'
name: The Dinner Table Club
nav: Providers
network: true
overview: 'The Dinner Table Club is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Social Dinners, Event, Restaurant, Corporate, and Brands.


  The Dinner Table Club''s developer surface includes documentation and 11 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.43
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 68.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.4
  provenance:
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
  name: The Dinner Table Club Domain Security
  slug: thedinnertable-club-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: thedinnertable-club
tags:
- Social Dinners
- Event
- Restaurant
- Corporate
- Brands
website: https://thedinnertable.club/
---
