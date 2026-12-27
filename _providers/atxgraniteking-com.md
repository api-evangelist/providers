---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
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
    auth_clarity: false
    cli: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public pricing and countertop information API via MCP tools endpoint.
  name: ATX Granite King API
  slug: atx-granite-king-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/atxgraniteking-com/plans/atxgraniteking-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/atxgraniteking-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/atxgraniteking-com/llms/atxgraniteking-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/atxgraniteking-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/atxgraniteking-com/mcp/atxgraniteking-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/atxgraniteking-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/atxgraniteking-com/hosts/atxgraniteking-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/atxgraniteking-com-hosts.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://atxgraniteking.com/ar/pricing/
- group: docs
  title: ''
  type: Documentation
  url: https://atxgraniteking.com/guides/
- group: auth
  href: https://artifacts.apis.io/atxgraniteking-com/security/atxgraniteking-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atxgraniteking-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://atxgraniteking.com/
coverage:
  checked: '2026-11-02'
  detail: The provider offers a public MCP tools endpoint but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specification is published.
  evidence:
  - status: 200
    url: https://atxgraniteking.com/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-02'
description: ATX Granite King provides granite, quartz, and quartzite countertop services in Austin and Central Texas. Customers select from a live inventory of 299 slabs, which are templated, fabricated, and installed by the crew, with sink installation included. The company emphasizes flat, honest pricing per square foot and offers both standard and large‑scale projects.
image: https://atxgraniteking.com/assets/logo.svg
layout: provider
mcp_servers:
- description: Remote MCP server at atxgraniteking.com.
  name: ATX Granite King MCP Server
  slug: atxgraniteking-com-mcp-yml
modified: '2026-11-02'
name: ATX Granite King
nav: Providers
network: true
overview: 'ATX Granite King is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Granite, Quartz, Countertops, Austin, and Home Improvement.


  ATX Granite King''s developer surface includes pricing, documentation, and 6 more developer resources.'
plans:
- name: ATX Granite King Plans Pricing
  plan_count: 2
  slug: atxgraniteking-com-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: ATX Granite King Rate Limits
  slug: atxgraniteking-com-rate-limits
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 13.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.53
  coverage:
    artifact_dirs: 21
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.5
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/atxgraniteking-com/atxgraniteking-com-2026-12-08T193224.png
security:
- kind: authentication
  name: ATX Granite King Authentication
  slug: atxgraniteking-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: ATX Granite King Domain Security
  slug: atxgraniteking-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: atxgraniteking-com
tags:
- Granite
- Quartz
- Countertops
- Austin
- Home Improvement
website: https://atxgraniteking.com/
---
