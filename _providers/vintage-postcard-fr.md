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
api_count: 1
apis:
- description: Boutique française d'affiches vintage avec recherche, détail, catalogue et commande via MCP tools.
  name: Vintage Postcard API
  slug: vintage-postcard-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/vintage-postcard-fr/llms/vintage-postcard-fr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vintage-postcard-fr-llms.txt
- group: agent
  href: https://artifacts.apis.io/vintage-postcard-fr/well-known/vintage-postcard-fr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vintage-postcard-fr-well-known.yml
- group: other
  href: https://artifacts.apis.io/vintage-postcard-fr/hosts/vintage-postcard-fr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vintage-postcard-fr-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vintage-postcard.fr/mentions-legales
- group: auth
  href: https://artifacts.apis.io/vintage-postcard-fr/security/vintage-postcard-fr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vintage-postcard-fr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vintage-postcard.fr/
- group: agent
  title: ''
  type: llms
  url: https://vintage-postcard.fr/llms.txt
- group: agent
  title: ''
  type: MCP
  url: https://vintage-postcard.fr/mcp
- group: other
  title: ''
  type: Catalog
  url: https://vintage-postcard.fr/feed/products.json
coverage:
  checked: '2026-11-28'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract is published; only an MCP JSON‑RPC endpoint and llms.txt are available.
  evidence:
  - status: 405
    url: https://vintage-postcard.fr/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: Vintage Postcard is a French boutique offering a curated collection of vintage travel posters and postcards from around the world. The shop features 90 posters spanning 44 countries, available in various formats (A5, A4, A3) with optional framing and free shipping on orders over €30. Products are printed in France and showcase iconic cityscapes, islands, and landscapes, catering to décor enthusiasts seeking nostalgic travel art.
image: https://vintage-postcard.fr/logo.png
layout: provider
modified: '2026-11-27'
name: Vintage Postcard
nav: Providers
network: true
overview: Vintage Postcard is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Vintage, Posters, and French.
random_paper: 0
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 9.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.64
  coverage:
    artifact_dirs: 8
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vintage Postcard Domain Security
  slug: vintage-postcard-fr-domain-security
  summary_line: TLSv1.2 · DMARC
slug: vintage-postcard-fr
tags:
- Company
- E-Commerce
- Vintage
- Posters
- French
website: https://vintage-postcard.fr/
---
