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
  href: https://artifacts.apis.io/albo/security/albo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/albo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.albo.com/
- group: operate
  title: ''
  type: Support
  url: https://ayuda.albo.mx/hc/es-419
- group: commercial
  title: ''
  type: Pricing
  url: https://www.albo.com/albo/costos-y-comisiones.html
- group: start
  title: ''
  type: SignUp
  url: https://onboarding.albo.live/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.albo.com/albo/terminos-y-condiciones.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.albo.com/albo/aviso-de-privacidad.html
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/albomx/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/albomx
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCBG0r1P06VUp8XrbN_OPNpA
- group: agent
  href: https://artifacts.apis.io/albo/llms/albo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/albo-llms.txt
- group: commercial
  href: https://artifacts.apis.io/albo/terms/albo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/albo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/albo/privacy/albo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/albo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/albo/eligibility/albo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/albo-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/albo/data-license/albo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/albo-data-license.yml
coverage:
  checked: '2026-08-06'
  detail: Albo ships only end-user apps — every developer-shaped hostname (api., developers., developer., docs., business., negocios. on both albo.com and albo.mx) fails to resolve, and the Webflow marketing site answers 404 for /openapi.json, /llms.txt, /api-docs and every /.well-known/ path.
  evidence:
  - status: 0
    url: https://developers.albo.com/
  - status: 0
    url: https://api.albo.mx/
  - status: 404
    url: https://www.albo.com/openapi.json
  - status: 404
    url: https://www.albo.com/.well-known/agent-card.json
  - status: 404
    url: https://www.albo.com/developers
  reason: no-developer-program
  state: none
created: '2026-08-06'
description: 'Albo (albo.com, formerly albo.mx) is a Mexican digital financial services company founded in 2016 and operating since 2022 as an Institución de Fondos de Pago Electrónico (IFPE) authorized by the Comisión Nacional Bancaria y de Valores (CNBV) and regulated by Banco de México. Albo ships a mobile-first personal account with a Mastercard debit card — SPEI transfers, bill payments, cash deposit and withdrawal at partner locations, and real-time notifications — alongside "albo empresa", a business account for payroll, employee cards, and bulk dispersion of up to 3,000 transactions at a time. Adjacent credit (abea, by Aureo Lab) and crypto (albit, by Indigo DeFi) products are offered by independent partners. Albo publishes no public developer program: no developer portal, API reference, OpenAPI/AsyncAPI specification, SDK, webhook catalog, or sandbox was found on any albo.com, albo.mx or albo.live host.'
image: https://cdn.prod.website-files.com/6a0bcc576e3f8669b332d482/6a456f99a236466733228c78_logo_albo.png
layout: provider
modified: '2026-08-06'
name: Albo
nav: Providers
network: true
overview: 'Albo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Banking, Financial Services, Fintech, and Neobank.


  Albo''s developer surface includes support, pricing, signup flow, YouTube channel, and 11 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.89
      facet: regulatory
      mean: 20.4
      score: 7.8
      weight: 0.15
    base: 14.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.25
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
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
  previous_composite: 12.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/albo/albo-2026-08-07T161145.png
security:
- kind: domain-security
  name: Albo Domain Security
  slug: albo-domain-security
  summary_line: TLSv1.3 · DMARC
slug: albo
tags:
- Company
- Banking
- Financial Services
- Fintech
- Neobank
- Digital Banking
- Payments
- Mexico
- Latin America
- Consumer Finance
website: https://www.albo.com/
---
