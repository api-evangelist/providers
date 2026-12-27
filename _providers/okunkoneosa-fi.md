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
    well_known_catalog: true
  schema_version: '0.2'
  score: 7.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/okunkoneosa-fi/llms/okunkoneosa-fi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/okunkoneosa-fi-llms.txt
- group: agent
  href: https://artifacts.apis.io/okunkoneosa-fi/mcp/okunkoneosa-fi-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/okunkoneosa-fi-mcp.yml
- group: agent
  href: https://artifacts.apis.io/okunkoneosa-fi/well-known/okunkoneosa-fi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/okunkoneosa-fi-well-known.yml
- group: other
  href: https://artifacts.apis.io/okunkoneosa-fi/hosts/okunkoneosa-fi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/okunkoneosa-fi-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://okunkoneosa.fi/sivu/kayttoehdot
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://okunkoneosa.fi/sivu/tietosuoja
- group: auth
  href: https://artifacts.apis.io/okunkoneosa-fi/security/okunkoneosa-fi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/okunkoneosa-fi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://okunkoneosa.fi/
coverage:
  checked: '2026-11-19'
  detail: Documentation page https://okunkoneosa.fi/api returns 404 and no OpenAPI spec is available.
  evidence:
  - status: 404
    url: https://okunkoneosa.fi/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Okun Koneosa Oy is a Finnish industrial parts supplier based in Outokumpu, offering a wide range of machinery components, hydraulic and pneumatic accessories, and tools through its online store. The company provides free delivery over €150, a 14‑day return policy, and supports various payment methods via Paytrail. It serves both B2B and B2C customers with over 6,400 products in stock, emphasizing quality and customer service.
image: https://okunkoneosa.fi/static/img/logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at okunkoneosa.fi.
  name: Okun Koneosa Oy MCP Server
  slug: okunkoneosa-fi-mcp-yml
modified: '2026-11-19'
name: Okun Koneosa Oy
nav: Providers
network: true
overview: Okun Koneosa Oy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Industrial, Parts, Supplier, and Finland.
random_paper: 9
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 9.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.41
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 0.0
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - finland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.4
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
  name: Okun Koneosa Oy Domain Security
  slug: okunkoneosa-fi-domain-security
  summary_line: TLSv1.3 · HSTS
slug: okunkoneosa-fi
tags:
- Company
- Industrial
- Parts
- Supplier
- Finland
website: https://okunkoneosa.fi/
---
