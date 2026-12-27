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
    mcp_registry_listing: listed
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
  score: 4.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/serversearcher-com/llms/serversearcher-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/serversearcher-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/serversearcher-com/mcp/serversearcher-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/serversearcher-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/serversearcher-com/hosts/serversearcher-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/serversearcher-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/serversearcher-com/vendors/serversearcher-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/serversearcher-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.serversearcher.com/about/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.serversearcher.com/about/privacy/
- group: company
  title: ''
  type: Blog
  url: https://www.serversearcher.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ServerSearcher
- group: auth
  href: https://artifacts.apis.io/serversearcher-com/security/serversearcher-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/serversearcher-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://serversearcher.com/
coverage:
  checked: '2026-11-24'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable spec found despite documentation pages.
  evidence:
  - status: 0
    url: https://api.serversearcher.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: ServerSearcher is a comprehensive platform that helps users discover and compare server hosting solutions, including cloud, VPS, and dedicated servers. It aggregates data from dozens of providers across 57 cities worldwide, offering up-to-date pricing, specifications, GPU credits, and promotional offers. Users can search by location, provider, or hardware requirements, and the site also provides methodology, privacy policy, and terms of service information.
image: https://www.serversearcher.com/api/og?title=Compare+servers+by+price+and+spec&subtitle=Dedicated%2C+virtual+and+cloud%2C+from+every+major+provider
layout: provider
mcp_servers:
- description: Remote MCP server at www.serversearcher.com.
  name: ServerSearcher MCP Server
  slug: serversearcher-com-mcp-yml
modified: '2026-11-24'
name: ServerSearcher
nav: Providers
network: true
overview: 'ServerSearcher is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Cloud, Hosting, Comparison, Servers, and VPS.


  ServerSearcher''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 10.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.32
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 2.3
    discoverability: 58.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.3
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ServerSearcher Domain Security
  slug: serversearcher-com-domain-security
  summary_line: TLSv1.3
slug: serversearcher-com
tags:
- Cloud
- Hosting
- Comparison
- Servers
- VPS
website: https://serversearcher.com/
---
