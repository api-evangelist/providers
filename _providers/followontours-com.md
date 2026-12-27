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
- description: API for Follow On Tours, providing travel booking and information services.
  name: Follow On Tours API
  slug: follow-on-tours-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/followontours-com/llms/followontours-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/followontours-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/followontours-com/mcp/followontours-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/followontours-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/followontours-com/hosts/followontours-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/followontours-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/followontours-com/vendors/followontours-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/followontours-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.followontours.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.followontours.com/blog
- group: auth
  href: https://artifacts.apis.io/followontours-com/security/followontours-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/followontours-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://followontours.com/
coverage:
  checked: '2026-11-08'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found despite probing known hosts.
  evidence:
  - status: 200
    url: https://www.followontours.com/api/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: Follow On Tours offers bespoke sports travel experiences, specializing in cricket, golf, rugby and polo tours across South Africa, New Zealand, India, Australia, Argentina and more. With 17 years of expertise, they provide personalized group travel, leveraging deep industry knowledge and connections to deliver premium, tailored itineraries for sports enthusiasts worldwide.
image: https://www.followontours.com/og-default.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at www.followontours.com.
  name: Follow On Tours MCP Server
  slug: followontours-com-mcp-yml
modified: '2026-11-08'
name: Follow On Tours
nav: Providers
network: true
overview: 'Follow On Tours is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Sports, Cricket, Golf, and Tours.


  Follow On Tours'' developer surface includes engineering blog and 7 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.05
      facet: regulatory
      mean: 15.1
      score: 8.1
      weight: 0.15
    base: 8.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.78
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
    developer_ergonomics: 2.3
    discoverability: 66.7
    operational_transparency: 0.0
  previous_composite: 7.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/followontours-com/followontours-com-2026-12-08T210336.png
security:
- kind: domain-security
  name: Follow On Tours Domain Security
  slug: followontours-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: followontours-com
tags:
- Travel
- Sports
- Cricket
- Golf
- Tours
website: https://followontours.com/
---
