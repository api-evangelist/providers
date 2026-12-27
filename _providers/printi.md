---
access_model:
  confidence: low
  gated: partner
  gated_source:
  - tag:Partner Gated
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
api_count: 3
apis:
- description: Modeled catalog surface for browsing Printi's printable product lines (business cards, flyers, stationery, labels, packaging, promotional items) and their configurable options - format, paper stock, f
  name: Printi Products Catalog API
  slug: printi-products-catalog-api
- description: 'Modeled quoting surface that returns a price for a chosen product configuration - product, format, paper, finish, quantity, and delivery - mirroring the storefront''s dynamic configurator (for example '
  name: Printi Quotes and Pricing API
  slug: printi-quotes-pricing-api
- description: 'Modeled order surface for submitting an accepted quote as a print order, attaching artwork, and tracking production and delivery status. Inferred from the retired Printi developer portal and Printi''s '
  name: Printi Orders API
  slug: printi-orders-api
artifact_total: 5
common:
- group: company
  title: ''
  type: Blog
  url: https://www.printi.com.br/blog
- group: auth
  href: https://artifacts.apis.io/printi/security/printi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/printi-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/printi/security/printi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/printi-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/printi
- group: company
  title: ''
  type: Website
  url: https://www.printi.com.br
- group: other
  title: ''
  type: Reseller
  url: https://www.printi.com.br/comprar-com-vendedor
created: '2026-07-11'
description: Printi is a Brazilian online commercial print marketplace founded in 2012 and based in Barueri / Sao Paulo, offering business cards, flyers, stationery, labels and stickers, packaging, brochures and folders, and promotional items through an online configurator that prices each job dynamically by format, paper, finish, and quantity. Printi is a Cimpress brand - Vistaprint took a minority stake in 2014 and Cimpress acquired a majority stake in 2020 - and sits in the same Cimpress portfolio as Vistaprint. Printi formerly published a public developer portal at developer.printi.com.br ("Printi API", hosted on ReadMe with a Run in Postman button) covering catalog, quoting, and order operations, but that portal is no longer resolvable and appears decommissioned. There is no live, documented, self-serve public API today; programmatic and reseller integration is now partner-gated, channeled through Cimpress's mass-customization / developer platform and Printi's "Comprar com Vendedor"
  reseller channel. The APIs below are modeled from the historical portal and observable storefront behavior - they are NOT sourced from a currently published public specification (see review.yml, endpointsModeled).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/printi.png
layout: provider
modified: '2026-10-06'
name: Printi
nav: Providers
network: true
overview: 'Printi is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Printing, Print on Demand, Commercial Print, Marketplace, and E-Commerce.


  Printi''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 7.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.84
  coverage:
    artifact_dirs: 5
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 62.5
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 7.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/printi/printi-2026-09-02T152040.png
security:
- kind: domain-security
  name: Printi Domain Security
  slug: printi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Printi Vulnerability Disclosure
  slug: printi-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: printi
tags:
- Printing
- Print on Demand
- Commercial Print
- Marketplace
- E-Commerce
- Brazil
- Cimpress
website: https://www.printi.com.br
---
