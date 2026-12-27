---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/vekia/plans/vekia-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vekia-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/vekia/rate-limits/vekia-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vekia-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/vekia/mcp/vekia-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vekia-mcp.yml
- group: company
  title: ''
  type: Website
  url: https://www.vekia.fr/
- group: company
  title: ''
  type: Blog
  url: https://www.vekia.fr/en/supply-chain-blog/
- group: operate
  title: ''
  type: Contact
  url: https://www.vekia.fr/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vekia.fr/en/privacy-policy/
- group: agent
  href: https://artifacts.apis.io/vekia/well-known/vekia-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vekia-well-known.yml
- group: auth
  href: https://artifacts.apis.io/vekia/security/vekia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vekia-domain-security.yml
- group: design
  href: https://artifacts.apis.io/vekia/conformance/vekia-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vekia-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vekia/llms/vekia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vekia-llms.txt
- group: other
  href: https://artifacts.apis.io/vekia/privacy/vekia-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vekia-privacy-policy.yml
coverage:
  checked: '2026-08-17'
  detail: Vekia sells Vekia Engine as an enterprise supply-chain platform that its own team wires into a customer's ERP, and publishes no developer program at all — api.vekia.fr, docs.vekia.fr and developer.vekia.fr do not resolve, /developers and /api return the site 404, and the only machine-readable surfaces on www.vekia.fr are its WordPress REST namespace and an OAuth-gated WordPress MCP endpoint, neither of which is the product API.
  evidence:
  - status: 404
    url: https://www.vekia.fr/developers
  - status: 404
    url: https://www.vekia.fr/api
  - status: 404
    url: https://www.vekia.fr/openapi.json
  - status: 404
    url: https://www.vekia.fr/.well-known/agent-card.json
  - status: 403
    url: https://www.vekia.fr/wp-json/mcp/mcp-oauth-server
  reason: no-developer-program
  state: none
created: '2026-08-17'
description: Vekia is a French supply-chain software vendor founded in 2008 in Lille by Manuel Davy (Vekia SAS, 143 rue d'Athènes, 59800 Lille, RCS Lille Métropole 503 225 716). Its platform, Vekia Engine, applies probabilistic artificial intelligence and machine learning to demand and stock forecasting, then generates optimised purchase-order proposals that are pushed back into the customer's existing ERP rather than replacing it, alongside shortage-risk alerting and a logistics control tower. Vekia Disrupt covers disruption and shortage management. The platform is hosted on Microsoft Azure in Europe and marketed to retail and specialised distribution, e-commerce, industry, energy and telecom, with published case studies at ENGIE, Mr Bricolage and Okaïdi. Vekia publishes no public API, no developer portal, no API reference and no machine-readable contract; ERP, WMS and TMS integration is delivered as a project by Vekia rather than through a self-serve developer surface.
image: https://www.vekia.fr/wp-content/uploads/2019/04/solution-supply-chain-vekia.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.vekia.fr over HTTP requiring OAuth.
  name: Vekia MCP Server
  slug: vekia-wordpress-mcp
modified: '2026-08-17'
name: Vekia
nav: Providers
network: true
overview: 'Vekia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Supply Chain, Demand Forecasting, Inventory Optimization, and Replenishment.


  Vekia''s developer surface includes engineering blog and 11 more developer resources.'
plans:
- name: Vekia Plans Pricing
  plan_count: 0
  slug: vekia-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 0
  name: Vekia Rate Limits
  slug: vekia-rate-limits
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.16
      facet: regulatory
      mean: 15.1
      score: 14.0
      weight: 0.15
    base: 10.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.21
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 51.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 10.2
  provenance:
    conformance: first-party
    mcp: site-plugin
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vekia/vekia-2026-09-02T165609.png
security:
- kind: domain-security
  name: Vekia Domain Security
  slug: vekia-domain-security
  summary_line: TLSv1.3 · DMARC
slug: vekia
tags:
- Company
- Supply Chain
- Demand Forecasting
- Inventory Optimization
- Replenishment
- Retail
- Machine Learning
- Artificial Intelligence
- Logistics
- France
website: https://www.vekia.fr/
---
