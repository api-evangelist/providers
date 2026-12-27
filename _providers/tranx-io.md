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
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/tranx-io/plans/tranx-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tranx-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/tranx-io/llms/tranx-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tranx-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/tranx-io/mcp/tranx-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tranx-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/tranx-io/hosts/tranx-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tranx-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/tranx-io/vendors/tranx-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tranx-io-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://tranx.io/support
- group: auth
  href: https://artifacts.apis.io/tranx-io/security/tranx-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tranx-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tranx.io/
- group: docs
  title: ''
  type: Documentation
  url: https://tranx.io/mcp
- group: docs
  title: ''
  type: APIReference
  url: https://tranx.io/api/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://tranx.io/how-it-works
- group: commercial
  title: ''
  type: Pricing
  url: https://tranx.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://tranx.io/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tranx.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tranx.io/terms
coverage:
  checked: '2026-11-27'
  detail: Provider only offers an MCP endpoint without a published OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec.
  evidence:
  - status: 405
    url: https://tranx.io/api/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: TranX is a software company based in Taipei, Taiwan, founded by ex-Mozilla engineers. It builds Alice, an AI marketing agent that helps businesses improve their visibility in AI answers and organic search by monitoring AI citations, analyzing gaps, and providing content improvement suggestions. The platform offers 24/7 monitoring, traffic insights, and tools for small teams and business leaders without technical expertise.
image: https://tranx.io/en/opengraph-image?72726275e062ad9d
layout: provider
mcp_servers:
- description: Remote MCP server at tranx.io.
  name: TranX MCP Server
  slug: tranx-io-mcp-yml
modified: '2026-11-26'
name: TranX
nav: Providers
network: true
overview: 'TranX is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Marketing, Visibility, Software-as-a-Service, and Taiwan.


  TranX''s developer surface includes support, documentation, API reference, getting-started guide, pricing, engineering blog, and 9 more developer resources.'
plans:
- name: TranX Plans Pricing
  plan_count: 3
  slug: tranx-io-plans-pricing
random_paper: 18
score:
  band: emerging
  composite: 21.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 22.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.42
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 31.4
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - taiwan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TranX Domain Security
  slug: tranx-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tranx-io
tags:
- Artificial Intelligence
- Marketing
- Visibility
- Software-as-a-Service
- Taiwan
website: https://tranx.io/
---
