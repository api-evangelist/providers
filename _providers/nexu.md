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
  href: https://artifacts.apis.io/nexu/security/nexu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nexu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nexu.mx/
- group: company
  title: ''
  type: About
  url: https://www.nexu.mx/quienes-somos/
- group: operate
  title: ''
  type: Support
  url: https://www.nexu.mx/contacto-cliente/
- group: operate
  title: ''
  type: FAQ
  url: https://www.nexu.mx/faq/
- group: company
  title: ''
  type: Blog
  url: https://www.nexu.mx/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.nexu.mx/blog/rss
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nexu.mx/terminos_y_condiciones
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nexu.mx/aviso_de_privacidad
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/nexu-mx/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/nexu.mx/
- group: company
  title: ''
  type: Careers
  url: https://nexu.breezy.hr/
- group: agent
  href: https://artifacts.apis.io/nexu/llms/nexu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nexu-llms.txt
- group: commercial
  href: https://artifacts.apis.io/nexu/terms/nexu-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nexu-terms-of-service.yml
coverage:
  checked: '2026-08-26'
  detail: Nexu ships only an end-user Angular application for car buyers and a staff portal at team.nexu.mx - there is no developer page, no API reference and no machine-readable contract on any host, and the customer app's own bundled config declares an empty, same-origin private API base.
  evidence:
  - status: 404
    url: https://www.nexu.mx/openapi.json
  - status: 404
    url: https://www.nexu.mx/.well-known/agent-card.json
  - status: 404
    url: https://landing.nexu.mx/llms.txt
  - status: 200
    url: https://www.nexu.mx/sitemap.xml
  reason: no-developer-program
  state: none
created: '2026-08-26'
description: Nexu is a Mexico City fintech that provides automotive financing at the point of sale. Founded in 2014 by Abdon Nacif and Fernando Gomez Arriola, the company began as an auto price and comparison site and now operates a digital lending platform used by car dealerships across Mexico to originate credit and leasing offers in real time. Nexu underwrites and funds two consumer products - credito automotriz (auto credit) and arrendamiento (leasing with a purchase option and no residual), distributed through partnerships with more than ten OEM dealer networks including Nissan, Volkswagen, Kia, Hyundai, Mazda, Honda, Ford, Chevrolet, BMW and Audi. Applicants complete an onboarding and identity flow in a browser application at nexu.mx and receive a decision without visiting a branch. The company has raised roughly $73M across five equity rounds, plus debt facilities, from Valor Capital Group, Altos Ventures, Wollef, Architect Capital, Clocktower, Tresalia Capital, FJ Labs, Gilgamesh
  Ventures and others. As of this profiling pass Nexu publishes no public API, developer portal, SDK or machine-readable contract of any kind - see x-coverage below.
image: https://nexu-rebranding-2025.s3.us-east-1.amazonaws.com/logo/png/logo-blue.png
layout: provider
modified: '2026-08-26'
name: Nexu
nav: Providers
network: true
overview: 'Nexu is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Fintech, Lending, and Auto Finance.


  Nexu''s developer surface includes support, FAQ, engineering blog, and 11 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 5.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 7.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.98
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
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
  previous_composite: 5.0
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
screenshot: https://apis.io/screenshots/nexu/nexu-2026-09-02T150753.png
security:
- kind: domain-security
  name: Nexu Domain Security
  slug: nexu-domain-security
  summary_line: TLSv1.3 · DMARC
slug: nexu
tags:
- Company
- Financial Services
- Fintech
- Lending
- Auto Finance
- Leasing
- Automotive
- Consumer Credit
- Mexico
website: https://www.nexu.mx/
---
