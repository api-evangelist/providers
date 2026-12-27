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
- description: API for Pegarex vehicle listings and search
  name: Pegarex API
  slug: pegarex-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/pegarex-com-br/llms/pegarex-com-br-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pegarex-com-br-llms.txt
- group: agent
  href: https://artifacts.apis.io/pegarex-com-br/well-known/pegarex-com-br-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pegarex-com-br-well-known.yml
- group: other
  href: https://artifacts.apis.io/pegarex-com-br/hosts/pegarex-com-br-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pegarex-com-br-hosts.yml
- group: auth
  href: https://artifacts.apis.io/pegarex-com-br/security/pegarex-com-br-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pegarex-com-br-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pegarex.com.br/
- group: docs
  title: ''
  type: APIReference
  url: https://pegarex.com.br/api/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://pegarex.com.br/precos
created: '2026-11-20'
description: PegaRex is a Brazilian online platform that provides an intelligent vehicle search engine for used cars. It aggregates listings from multiple dealers and private sellers, offering price comparisons, detailed specifications, and filtering options by make, model, year, and price range. Users can browse vehicles such as Chevrolet Onix, Hyundai HB20, Toyota Corolla, Volkswagen Polo, Jeep Compass, Fiat Strada, and many others. The service aims to simplify the car buying process by presenting transparent pricing and comprehensive vehicle data in a user‑friendly interface.
image: https://pegarex.com.br/og/pegarex-2.png
layout: provider
modified: '2026-11-20'
name: PegaRex
nav: Providers
network: true
overview: 'PegaRex is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automotive, Marketplace, Brazil, and Used Cars.


  PegaRex''s developer surface includes API reference, pricing, and 5 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 9.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.6
  coverage:
    artifact_dirs: 6
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PegaRex Domain Security
  slug: pegarex-com-br-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pegarex-com-br
tags:
- Company
- Automotive
- Marketplace
- Brazil
- Used Cars
website: https://pegarex.com.br/
---
