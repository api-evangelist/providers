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
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/tonzar-com/llms/tonzar-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tonzar-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/tonzar-com/mcp/tonzar-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tonzar-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/tonzar-com/hosts/tonzar-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tonzar-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tonzar-com/vendors/tonzar-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tonzar-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tonzar.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tonzar.com/privacy
- group: auth
  href: https://artifacts.apis.io/tonzar-com/security/tonzar-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tonzar-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tonzar.com/
coverage:
  checked: '2026-11-26'
  detail: No public API documentation or machine‑readable contract was found on the provider’s website.
  evidence:
  - status: 200
    url: https://tonzar.com/
  reason: no-developer-program
  state: none
created: '2026-11-26'
description: Tonzar B2B is a Russian B2B marketplace connecting manufacturers, suppliers, and wholesalers with buyers. It offers a searchable catalog of over 200,000 industrial products, providing verified manufacturer information, product specifications, and live pricing. The platform aims to streamline procurement and sourcing for businesses by aggregating quality products made in Russia and facilitating direct communication between sellers and buyers.
image: https://tonzar.com/img/og-image-tonzar.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at tonzar.com.
  name: Tonzar B2B MCP Server
  slug: tonzar-com-mcp-yml
modified: '2026-11-26'
name: Tonzar B2B
nav: Providers
network: true
overview: Tonzar B2B is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include B2B, Marketplace, Russian, Manufacturing, and Suppliers.
random_paper: 34
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 8.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.3
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - russia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tonzar B2B Domain Security
  slug: tonzar-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tonzar-com
tags:
- B2B
- Marketplace
- Russian
- Manufacturing
- Suppliers
website: https://tonzar.com/
---
