---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
- description: MCP integration for KAYOUPU platform, providing access to mobile data plan data.
  name: KAYOUPU MCP
  slug: mcp
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/kayoupu-com/plans/kayoupu-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kayoupu-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/kayoupu-com/llms/kayoupu-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kayoupu-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/kayoupu-com/mcp/kayoupu-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kayoupu-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/kayoupu-com/hosts/kayoupu-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kayoupu-com-hosts.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.kayoupu.com/plans
- group: docs
  title: ''
  type: Documentation
  url: https://www.kayoupu.com/guides
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.kayoupu.com/developers/mcp
- group: auth
  href: https://artifacts.apis.io/kayoupu-com/security/kayoupu-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kayoupu-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kayoupu.com/
coverage:
  checked: '2026-11-13'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract is published; only an MCP JSON‑RPC endpoint is listed.
  evidence:
  - status: 405
    url: https://www.kayoupu.com/api/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-13'
description: KAYOUPU is an independent platform that aggregates and compares mobile data plans and broadband packages across Chinese carriers. It provides detailed plan information, pricing, data allowances, and contract terms, helping users select the most suitable option based on region and budget. The site includes guides, policy details, and a developer MCP integration, and it does not host actual carrier services.
image: https://www.kayoupu.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.kayoupu.com.
  name: KAYOUPU MCP Server
  slug: kayoupu-com-mcp-yml
modified: '2026-11-13'
name: KAYOUPU
nav: Providers
network: true
overview: 'KAYOUPU is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Mobile, Data Plans, Comparison, China, and Telecommunications.


  KAYOUPU''s developer surface includes pricing, documentation, and 7 more developer resources.'
plans:
- name: KAYOUPU Plans Pricing
  plan_count: 4
  slug: kayoupu-com-plans-pricing
random_paper: 26
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.78
      facet: regulatory
      mean: 20.4
      score: 1.9
      weight: 0.15
    base: 17.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.42
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 66.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 1.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kayoupu-com/kayoupu-com-2026-12-08T222529.png
security:
- kind: domain-security
  name: KAYOUPU Domain Security
  slug: kayoupu-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: kayoupu-com
tags:
- Mobile
- Data Plans
- Comparison
- China
- Telecommunications
website: https://kayoupu.com/
---
