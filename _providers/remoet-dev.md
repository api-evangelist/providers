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
- description: Remoet provides a job tracking MCP server with REST endpoints for agents and developers.
  name: Remoet MCP API
  slug: remoet-mcp-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/remoet-dev/llms/remoet-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/remoet-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/remoet-dev/mcp/remoet-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/remoet-dev-mcp.yml
- group: other
  href: https://artifacts.apis.io/remoet-dev/hosts/remoet-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/remoet-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/remoet-dev/vendors/remoet-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/remoet-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.remoet.dev/legal/terms-of-service
- group: build
  title: ''
  type: SDKs
  url: https://www.remoet.dev/tech/sdks
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.remoet.dev/legal/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.remoet.dev/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.remoet.dev/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.remoet.dev/hermes
- group: docs
  title: ''
  type: Documentation
  url: https://docs.remoet.dev/
- group: auth
  href: https://artifacts.apis.io/remoet-dev/security/remoet-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/remoet-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://remoet.dev/
coverage:
  checked: '2026-11-23'
  detail: Provider docs are public HTML/markdown but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract is available.
  evidence:
  - status: 200
    url: https://docs.remoet.dev/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: 'remoet-dev is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://res.cloudinary.com/remoet/image/upload/c_fill,w_2400,h_1200,g_center/c_limit,w_2400/f_jpg/q_auto/v1/blog/logo
layout: provider
mcp_servers:
- description: Remote MCP server at api.remoet.dev.
  name: Remoet MCP Server
  slug: remoet-dev-mcp-yml
modified: '2026-11-22'
name: Remoet
nav: Providers
network: true
overview: 'Remoet is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Job-Tracking and Career Platform.


  Remoet''s developer surface includes pricing, engineering blog, getting-started guide, documentation, and 9 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 16.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.15
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Remoet Domain Security
  slug: remoet-dev-domain-security
  summary_line: TLSv1.3 · HSTS
slug: remoet-dev
tags:
- Job-Tracking
- Career Platform
website: https://remoet.dev/
---
