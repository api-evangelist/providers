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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/nummerschilderen-com/llms/nummerschilderen-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nummerschilderen-com-llms.txt
- group: other
  href: https://artifacts.apis.io/nummerschilderen-com/hosts/nummerschilderen-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nummerschilderen-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/nummerschilderen-com/vendors/nummerschilderen-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nummerschilderen-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/nummerschilderen-com/security/nummerschilderen-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nummerschilderen-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nummerschilderen.com/
- group: company
  title: ''
  type: Blog
  url: https://nummerschilderen.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://nummerschilderen.com/faq/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nummerschilderen.com/privacybeleid/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nummerschilderen.com/algemene-voorwaarden/
coverage:
  checked: '2026-11-19'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract found despite probing known hosts.
  evidence:
  - status: error
    url: https://api.nummerschilderen.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Nummerschilderen.com is a Dutch e‑commerce retailer specializing in paint‑by‑numbers kits, offering personalized photo‑based kits and a wide range of themed collections such as animals, flowers, nature and classic masters. Founded on 1 July 2018, the company has grown from a one‑person operation to a full team serving over 18 000 satisfied customers across the Netherlands and Belgium, emphasizing high‑quality materials, sustainable production, and fast shipping.
image: https://nummerschilderen.com/wp-content/uploads/2026/05/homepage-assortment-eigen-foto-anchor-2026-v1.webp
layout: provider
modified: '2026-11-19'
name: Nummerschilderen
nav: Providers
network: true
overview: 'Nummerschilderen is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include E-Commerce, Paint-by-numbers, Personalized kits, Dutch, and Retail.


  Nummerschilderen''s developer surface includes engineering blog, documentation, and 7 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 11.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.6
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 10.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nummerschilderen Domain Security
  slug: nummerschilderen-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nummerschilderen-com
tags:
- E-Commerce
- Paint-by-numbers
- Personalized kits
- Dutch
- Retail
website: https://nummerschilderen.com/
---
