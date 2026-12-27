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
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Flightclaw remote MCP and REST API for flight search and booking, documented at https://flightclaw.com/docs
  name: Flightclaw API
  slug: flightclaw-api
artifact_total: 3
common:
- group: build
  href: https://artifacts.apis.io/flightclaw-com/cli/flightclaw-com-cli.yml
  title: ''
  type: CLI
  url: cli/flightclaw-com-cli.yml
- group: agent
  href: https://artifacts.apis.io/flightclaw-com/llms/flightclaw-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flightclaw-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/flightclaw-com/mcp/flightclaw-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/flightclaw-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/flightclaw-com/well-known/flightclaw-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flightclaw-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/flightclaw-com/hosts/flightclaw-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flightclaw-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/flightclaw-com/vendors/flightclaw-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flightclaw-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/flightclaw-com/security/flightclaw-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flightclaw-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flightclaw.com/
- group: docs
  title: ''
  type: Documentation
  url: https://flightclaw.com/docs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flightclaw.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flightclaw.com/privacy
coverage:
  checked: '2026-11-08'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, or gRPC specs were found.
  evidence:
  - status: 200
    url: https://flightclaw.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: Flightclaw provides a remote MCP server that enables AI agents to search, book, and track flight bookings across hundreds of airlines via the Duffel API. Agents can retrieve offers, create hosted checkout pages, manage traveler profiles, and receive price‑drop alerts, all through a simple HTTP‑based API with OAuth 2.1 authentication.
image: https://og-image-api.merchantai.workers.dev/?title=Flight%20booking%20for%20AI%20agents&subtitle=Search%20%E2%86%92%20offer%20%E2%86%92%20checkout%20link.%20MCP%20%2B%20REST.&template=tech
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.flightclaw.com requiring OAuth.
  name: flightclaw MCP Server
  slug: flightclaw-com-mcp-yml
modified: '2026-11-08'
name: flightclaw
nav: Providers
network: true
overview: 'flightclaw is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Flight Booking, AI Agents, MCP, and Travel.


  flightclaw''s developer surface includes CLI, documentation, and 9 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 12.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.8
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flightclaw-com/flightclaw-com-2026-12-08T205911.png
security:
- kind: domain-security
  name: flightclaw Domain Security
  slug: flightclaw-com-domain-security
  summary_line: TLSv1.3
slug: flightclaw-com
tags:
- Flight Booking
- AI Agents
- MCP
- Travel
website: https://flightclaw.com/
---
