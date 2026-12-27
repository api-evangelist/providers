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
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.comparaonline.com
- group: company
  title: ''
  type: About
  url: https://www.comparaonline.cl/quienes-somos
- group: company
  title: ''
  type: Blog
  url: https://www.comparaonline.cl/blog
- group: operate
  title: ''
  type: Support
  url: https://helpcentercl.comparaonline.com/hc/es-419
- group: operate
  title: ''
  type: HelpCenter
  url: https://helpcentercl.comparaonline.com/hc/es-419
- group: company
  title: ''
  type: Careers
  url: https://www.comparaonline.cl/trabaja-con-nosotros
- group: commercial
  title: ''
  type: TermsOfService
  url: https://helpcentercl.comparaonline.com/hc/es-419/articles/360016301291
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/comparaonline
- group: auth
  href: https://artifacts.apis.io/comparaonline/security/comparaonline-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/comparaonline-domain-security.yml
created: '2026-07-17'
description: ComparaOnline is a Latin American digital marketplace and licensed insurance broker that lets consumers compare and buy insurance and financial products in one place. Operating in Chile (comparaonline.cl), Brazil (comparaonline.com.br) and Colombia (comparaonline.com.co), it aggregates offers for auto insurance, mandatory SOAP accident insurance, travel, life, health and pet insurance alongside financial products such as mortgage, auto and consumer loans, credit cards and checking accounts. Its Chilean brokerage, Compara Online Corredora de Seguros SpA, is supervised by the Comision para el Mercado Financiero (CMF), and the company earns revenue as a broker collecting premiums and by referring users to partner banks and insurers. ComparaOnline is a fintech/insurtech portfolio company of Ribbit Capital. No public developer API or specification is currently published; this profile captures the company's public identity and web surface.
image: https://res.cloudinary.com/compara/image/upload/v1705589391/assets/logos/logo_2024.svg
layout: provider
modified: '2026-07-18'
name: ComparaOnline
nav: Providers
network: true
overview: 'ComparaOnline is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Insurance, Insurtech, and Comparison Marketplace.


  ComparaOnline''s developer surface includes engineering blog, support, and 7 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 3.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.19
      facet: regulatory
      mean: 16.6
      score: 2.0
      weight: 0.15
    base: 5.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.71
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - chile
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 3.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 2.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/comparaonline/comparaonline-2026-07-25T210144.png
security:
- kind: domain-security
  name: ComparaOnline Domain Security
  slug: comparaonline-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: comparaonline
tags:
- Company
- Fintech
- Insurance
- Insurtech
- Comparison Marketplace
- Insurance Broker
- Financial Services
- Latin America
- Chile
website: https://www.comparaonline.com
---
