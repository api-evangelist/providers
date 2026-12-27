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
  href: https://artifacts.apis.io/finaccess/security/finaccess-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/finaccess-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.finaccess.com.mx/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://grupofinaccess.com/en/aviso-de-privacidad/
- group: operate
  title: ''
  type: Support
  url: https://grupofinaccess.com/en/contacto/
- group: agent
  href: https://artifacts.apis.io/finaccess/llms/finaccess-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/finaccess-llms.txt
created: '2026-07-17'
description: Finaccess Mexico, S.A. de C.V., Sociedad Operadora de Fondos de Inversion, is an independent Mexican investment-fund operator (asset manager) authorized by the CNBV and the SHCP and regulated by Banco de Mexico. Founded in 2000 and headquartered in Mexico City, it is part of Grupo Finaccess and operates under the tagline "Acceso financiero para todos" (financial access for everyone). Finaccess manages the AXES family of mutual funds spanning short/medium/long-term local debt (AXES CP, MP, LP), domestic and international equity (AXES BMV, GLO, GSP, USA), dollar-denominated debt (AXES COB), and ESG equity (AXES ESG), and it distributes third-party funds from Franklin Templeton, Santander, and Scotiabank. It provides model portfolios, published rate-of-return tracking, and Morningstar-rated fund evaluation for retail and institutional clients. Finaccess publishes no public developer API; this profile carries company identity and domain-security enrichment only.
image: https://www.finaccess.com.mx/public_images/logo_finaccess.png
layout: provider
modified: '2026-07-19'
name: Finaccess
nav: Providers
network: true
overview: 'Finaccess is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Asset Management, Investment Funds, and Mutual Funds.


  Finaccess'' developer surface includes support and 4 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 8.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.8
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 6.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/finaccess/finaccess-2026-07-25T214602.png
security:
- kind: domain-security
  name: Finaccess Domain Security
  slug: finaccess-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: finaccess
tags:
- Company
- Financial Services
- Asset Management
- Investment Funds
- Mutual Funds
- Wealth Management
- Mexico
website: https://www.finaccess.com.mx/
---
