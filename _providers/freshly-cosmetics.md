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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/freshly-cosmetics/llms/freshly-cosmetics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/freshly-cosmetics-llms.txt
- group: agent
  href: https://artifacts.apis.io/freshly-cosmetics/well-known/freshly-cosmetics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/freshly-cosmetics-well-known.yml
- group: other
  href: https://artifacts.apis.io/freshly-cosmetics/hosts/freshly-cosmetics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/freshly-cosmetics-hosts.yml
- group: other
  href: https://artifacts.apis.io/freshly-cosmetics/vendors/freshly-cosmetics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/freshly-cosmetics-vendors.yml
- group: auth
  href: https://artifacts.apis.io/freshly-cosmetics/security/freshly-cosmetics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freshly-cosmetics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.freshlycosmetics.com/en/
coverage:
  checked: '2026-12-02'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found despite probing common spec locations on api.freshlycosmetics.com.
  evidence:
  - status: 0
    url: https://api.freshlycosmetics.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: Freshly Cosmetics® is a natural dermocosmetics brand based in Spain, offering a wide range of skin‑care, hair‑care and makeup products formulated with clinically tested ingredients. The company emphasizes sustainability, cruelty‑free formulations, and personalized beauty routines, providing detailed ingredient glossaries, product guides, and a loyalty programme for customers.
layout: provider
modified: '2026-12-02'
name: Freshly Cosmetics
nav: Providers
network: true
overview: Freshly Cosmetics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Dermocosmetics, Skincare, Hair Care, Body Care, and Makeup.
random_paper: 20
score:
  band: minimal
  composite: 4.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 6.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.15
  coverage:
    artifact_dirs: 9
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
    discoverability: 62.5
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - spain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 4.2
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/freshly-cosmetics/freshly-cosmetics-2026-12-08T210837.png
security:
- kind: domain-security
  name: Freshly Cosmetics Domain Security
  slug: freshly-cosmetics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: freshly-cosmetics
tags:
- Dermocosmetics
- Skincare
- Hair Care
- Body Care
- Makeup
- Kids
- Pregnancy
- Vegan
website: https://www.freshlycosmetics.com/en/
---
