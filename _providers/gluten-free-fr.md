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
- description: API providing product search, comparatives and article lookup for gluten‑free products.
  name: Gluten-Free API
  slug: gluten-free-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/gluten-free-fr/llms/gluten-free-fr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gluten-free-fr-llms.txt
- group: agent
  href: https://artifacts.apis.io/gluten-free-fr/well-known/gluten-free-fr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gluten-free-fr-well-known.yml
- group: other
  href: https://artifacts.apis.io/gluten-free-fr/hosts/gluten-free-fr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gluten-free-fr-hosts.yml
- group: auth
  href: https://artifacts.apis.io/gluten-free-fr/security/gluten-free-fr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gluten-free-fr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gluten-free.fr/
- group: company
  title: ''
  type: Blog
  url: https://gluten-free.fr/blog
- group: docs
  title: ''
  type: Documentation
  url: https://gluten-free.fr/guides
coverage:
  checked: '2026-11-10'
  detail: Provider documents API via MCP tools list but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://gluten-free.fr/api/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: gluten-free.fr is a French online platform providing guides, product comparisons, and detailed information about gluten‑free foods. It offers extensive articles on breads, pastas, cereals, and other products, helping consumers navigate certifications, pricing, and availability across major retailers. The site includes a blog, recipe ideas, and a comprehensive directory of gluten‑free items, aiming to support a healthier lifestyle for those avoiding gluten.
image: https://gluten-free.fr/og-default.png
layout: provider
modified: '2026-11-10'
name: gluten-free.fr
nav: Providers
network: true
overview: 'gluten-free.fr is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gluten-Free, Food, Guides, and French.


  gluten-free.fr''s developer surface includes engineering blog, documentation, and 5 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    base: 9.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.04
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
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
  previous_composite: 8.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gluten-free-fr/gluten-free-fr-2026-12-08T212555.png
security:
- kind: domain-security
  name: gluten-free.fr Domain Security
  slug: gluten-free-fr-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: gluten-free-fr
tags:
- Company
- Gluten-Free
- Food
- Guides
- French
website: https://gluten-free.fr/
---
