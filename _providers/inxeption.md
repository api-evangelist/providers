---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source: []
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
    mcp_server: false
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 0
coverage:
  checked: '2026-08-23'
  detail: Inxeption shut down on 2024-08-15 and the company's namespace is gone — every developer-facing host (api., docs., developer., developers., support., app., platform.inxeption.com) is NXDOMAIN, the github.com/inxeption organization still exists but holds zero public repositories, and no package named inxeption exists on npm, PyPI, RubyGems, crates.io or Packagist; the only host left is the apex, which now returns a serp.domains "premium aged domain" for-sale listing whose SPA catch-all answers HTTP 200 with the same HTML shell for /openapi.json, /llms.txt and every /.well-known/ path, and the Wayback record shows inxeption.com going 404 in September 2024 with no API reference or developer portal ever archived under it.
  evidence:
  - status: 200
    url: https://inxeption.com/
  - status: 200
    url: https://inxeption.com/openapi.json
  - status: 200
    url: https://inxeption.com/.well-known/agent-card.json
  - status: 200
    url: https://inxeption.com/llms.txt
  - status: 0
    url: https://api.inxeption.com/
  - status: 0
    url: https://docs.inxeption.com/
  - status: 0
    url: https://developer.inxeption.com/
  - status: 0
    url: https://support.inxeption.com/
  - status: 200
    url: https://api.github.com/orgs/inxeption/repos
  - status: 200
    url: https://registry.npmjs.org/-/v1/search?text=inxeption
  reason: defunct
  state: none
created: '2026-08-23'
description: 'Inxeption was a B2B "industrial commerce" software company founded in 2017 by serial entrepreneur Farzad Dibachi and headquartered in Silicon Valley (San Jose / Cupertino, California). It sold a cloud commerce platform that let manufacturers, distributors and wholesalers stand up a branded online storefront and digital product catalog, then manage quoting, contract-specific pricing, purchase orders, bulk and multimodal orders, freight and logistics, returns, payments and sales analytics from one place — a category it marketed as the "Industrial Commerce SuperApp". Its best-known product was Inxeption Zippy, launched in March 2019 with UPS after an equity investment from the UPS Strategic Enterprise Fund, which bundled UPS as the shipper of choice into the storefront. The company raised roughly $186M across its rounds, including a $125M Series E in January 2022. Inxeption shut down on 2024-08-15. It never operated a public developer program: no developer portal, API reference,
  OpenAPI/AsyncAPI/GraphQL contract, SDK or package was ever published, and its integration story was bespoke customer and EDI connections delivered under contract. Today only the apex domain resolves, and it no longer belongs to the company — it is listed for sale on the serp.domains domain marketplace. This profile is retained as a historical company record.'
layout: provider
modified: '2026-09-16'
name: Inxeption
nav: Providers
network: true
overview: Inxeption is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, B2B eCommerce, Supply Chain, and Logistics.
random_paper: 30
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 2
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  lifecycle: defunct
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: no_resolvable_host
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
slug: inxeption
tags:
- Company
- E-Commerce
- B2B eCommerce
- Supply Chain
- Logistics
- Freight
- Industrial
- Manufacturing
- Marketplace
- Order Management
- Defunct
---
