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
- group: auth
  href: https://artifacts.apis.io/flat/security/flat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flat-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://clau.com
- group: company
  title: ''
  type: Blog
  url: https://www.clau.com/elliving
- group: operate
  title: ''
  type: Support
  url: https://www.clau.com/preguntas-frecuentes
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.clau.com/aviso-de-privacidad
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.clau.com/docs/Terminos_y_condiciones_clau_web.pdf
created: '2026-07-17'
description: Flat (now operating as Clau) is a Mexican proptech real-estate marketplace and financial-services platform backed by 500 Global and Anthemis. Clau lets people buy and rent apartments and houses across major Mexican cities including Mexico City, Guadalajara, Monterrey, and Queretaro, and originates mortgage credit (Cofinavit, construction, land-purchase, and liquidity loans). It also offers property valuations, a price-map database, renovation services, and seller listing tools, alongside "El Living", its real-estate education blog. The company is consumer-facing and does not currently publish a public developer API; this profile was surfaced from the 500 Global and Anthemis portfolios and enriched with domain-security and identity signals.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/flat.png
layout: provider
modified: '2026-07-19'
name: Flat
nav: Providers
network: true
overview: 'Flat is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, PropTech, Fintech, and Mortgage.


  Flat''s developer surface includes engineering blog, support, and 4 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 4.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 6.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.12
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 4.1
  provenance: null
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
screenshot: https://apis.io/screenshots/flat/flat-2026-07-25T214716.png
security:
- kind: domain-security
  name: Flat Domain Security
  slug: flat-domain-security
  summary_line: TLSv1.3 · DMARC
slug: flat
tags:
- Company
- Real Estate
- PropTech
- Fintech
- Mortgage
- Marketplace
- Mexico
website: https://clau.com
---
