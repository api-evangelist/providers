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
- description: Travel booking API offering flight, hotel, and car rental packages for the Canary Islands.
  name: In Viaggio alle Canarie API
  slug: in-viaggio-alle-canarie-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/inviaggioallecanarie-it/llms/inviaggioallecanarie-it-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/inviaggioallecanarie-it-llms.txt
- group: agent
  href: https://artifacts.apis.io/inviaggioallecanarie-it/mcp/inviaggioallecanarie-it-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/inviaggioallecanarie-it-mcp.yml
- group: other
  href: https://artifacts.apis.io/inviaggioallecanarie-it/hosts/inviaggioallecanarie-it-hosts.yml
  title: ''
  type: Hosts
  url: hosts/inviaggioallecanarie-it-hosts.yml
- group: other
  href: https://artifacts.apis.io/inviaggioallecanarie-it/vendors/inviaggioallecanarie-it-vendors.yml
  title: ''
  type: Vendors
  url: vendors/inviaggioallecanarie-it-vendors.yml
- group: auth
  href: https://artifacts.apis.io/inviaggioallecanarie-it/security/inviaggioallecanarie-it-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inviaggioallecanarie-it-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://inviaggioallecanarie.it/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://inviaggioallecanarie.it/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://inviaggioallecanarie.it/press
coverage:
  checked: '2026-11-12'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found; only an MCP JSON-RPC endpoint is available.
  evidence:
  - status: 200
    url: https://inviaggioallecanarie.it/api/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: In Viaggio alle Canarie offers AI‑driven vacation packages to the Canary Islands, combining direct flights from Italy, hotel stays and optional car rentals or transfers. Their proprietary system continuously scans flight prices and hotel availability, publishing real‑time, verified offers with countdown timers. With over ten years of island expertise and direct agreements with partner accommodations, they provide accurate pricing and up‑to‑date availability for travelers seeking hassle‑free trips.
image: https://inviaggioallecanarie.it/og/default.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at inviaggioallecanarie.it.
  name: In Viaggio alle Canarie MCP Server
  slug: inviaggioallecanarie-it-mcp-yml
modified: '2026-11-12'
name: In Viaggio alle Canarie
nav: Providers
network: true
overview: In Viaggio alle Canarie is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Vacation, Canary Islands, Artificial Intelligence, and Flights.
random_paper: 0
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    base: 8.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.09
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 68.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/inviaggioallecanarie-it/inviaggioallecanarie-it-2026-12-08T221106.png
security:
- kind: domain-security
  name: In Viaggio alle Canarie Domain Security
  slug: inviaggioallecanarie-it-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: inviaggioallecanarie-it
tags:
- Travel
- Vacation
- Canary Islands
- Artificial Intelligence
- Flights
website: https://inviaggioallecanarie.it/
---
