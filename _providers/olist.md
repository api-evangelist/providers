---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://olist.com
- group: start
  title: Technology Partner Program (Parceiro Tecnológico)
  type: DeveloperPortal
  url: https://olist.com/programa-de-parceiros/parceiros-tech/
- group: start
  title: Partner Platform Login
  type: SignUp
  url: https://parceiros.olist.com/login
- group: operate
  title: Help Center (Central de Ajuda)
  type: Support
  url: https://ajuda.olist.com/
- group: company
  title: ''
  type: Blog
  url: https://olist.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://olist.com/precos/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/olist
- group: agent
  href: https://artifacts.apis.io/olist/well-known/olist-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/olist-well-known.yml
- group: auth
  href: https://artifacts.apis.io/olist/security/olist-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/olist-domain-security.yml
created: '2026-07-17'
description: Olist is a Brazilian commerce technology company headquartered in Curitiba, Paraná, offering an integrated ecosystem of solutions that automate business management for online sellers. Its products include an ERP for inventory, invoicing and order automation, a multi-marketplace Integration Hub (Mercado Livre, TikTok Shop and others), a POS for physical stores, a digital account with Pix payments, shipping and fulfillment (Envios), and storefront creation. Olist exposes robust partner APIs through its Technology Partner program ("Parceiro Tecnológico"), where approved developers receive test credentials and Swagger documentation to build and homologate integrations reaching 60,000+ merchants. The public API surface is gated behind partner registration; no open developer portal or OpenAPI specification is published.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/olist.png
layout: provider
modified: '2026-07-20'
name: Olist
nav: Providers
network: true
overview: 'Olist is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Marketplace, Payments, and Logistics.


  Olist''s developer surface includes signup flow, support, engineering blog, pricing, and 5 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.63
      facet: regulatory
      mean: 19.5
      score: 2.0
      weight: 0.15
    base: 13.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.62
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 10.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 2.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/olist/olist-2026-08-07T190120.png
security:
- kind: domain-security
  name: Olist Domain Security
  slug: olist-domain-security
  summary_line: TLSv1.3 · DMARC
slug: olist
tags:
- Company
- E-Commerce
- Marketplace
- Payments
- Logistics
- ERP
- Brazil
- Commerce
- Integration
website: https://olist.com
---
