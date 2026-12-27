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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://mottu.com.br/
- group: operate
  title: ''
  type: Support
  url: https://ajuda.mottu.cloud/pt-BR/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mottu.com.br/politica-de-privacidade/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mottu.com.br/termos-e-contratos-mottu
- group: start
  title: ''
  type: SignUp
  url: https://apps.apple.com/br/app/mottu-motos/id6504585254
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mottuapp
- group: auth
  href: https://artifacts.apis.io/mottu/security/mottu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mottu-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/mottu/llms/mottu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mottu-llms.txt
created: '2026-07-17'
description: Mottu is the leading motorcycle-rental ecosystem in Latin America, founded in 2020 in Sao Paulo, Brazil by Rubens Zanelatto. It rents motorcycles to gig and delivery couriers who lack access to traditional credit, bundling insurance, maintenance, 24-hour support and financial services (Mottu Pay) so workers can earn income through food delivery, e-commerce and last-mile logistics. Mottu has verticalized the value chain, running its own assembly line, parts and service network, and fleet-management software, and offers white-labeled last-mile delivery (Mottu Entregas) to more than 1,000 retailers across 100+ cities in Brazil and Mexico. Backed by QED Investors, Mottu has raised over US$150M. It operates as a consumer and B2B mobility/fintech app and does not publish a public developer API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mottu.png
layout: provider
modified: '2026-07-20'
name: Mottu
nav: Providers
network: true
overview: 'Mottu is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Mobility, Motorcycle Rental, and Last Mile Delivery.


  Mottu''s developer surface includes support, signup flow, and 6 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.36
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 11.4
  provenance: null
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
screenshot: https://apis.io/screenshots/mottu/mottu-2026-08-07T184345.png
security:
- kind: domain-security
  name: Mottu Domain Security
  slug: mottu-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mottu
tags:
- Company
- Fintech
- Mobility
- Motorcycle Rental
- Last Mile Delivery
- Logistics
- Brazil
- Latin America
- Gig Economy
website: https://mottu.com.br/
---
