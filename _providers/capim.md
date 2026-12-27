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
  url: https://www.capim.com.br/
- group: commercial
  title: ''
  type: Pricing
  url: https://capim.com.br/site/preco
- group: start
  title: ''
  type: SignUp
  url: https://dash.capim.com.br/#/sign-up
- group: start
  title: ''
  type: Login
  url: https://dash.capim.com.br/#/sign-in
- group: company
  title: ''
  type: Blog
  url: https://blog.capim.com.br/
- group: operate
  title: ''
  type: Support
  url: https://capim.com.br/site/fale-com-um-especialista
- group: commercial
  title: ''
  type: TermsOfService
  url: https://capim.com.br/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://capim.com.br/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/brcapim/
- group: auth
  href: https://artifacts.apis.io/capim/security/capim-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/capim-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/capim/terms/capim-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/capim-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/capim/privacy/capim-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/capim-privacy-policy.yml
created: '2026-07-17'
description: 'Capim is a Sao Paulo-based vertical SaaS and fintech company for the dental sector in Brazil, founded in 2021 by Marcelo Lutz and Roberto Biselli. Its platform pairs dental-clinic management software - appointment scheduling (Agenda Capim), digital patient records, and AI-driven patient reactivation - with embedded financial products: buy-now-pay-later patient financing (Financiamento Capim, up to 36 installments), direct-credit collections (Carne Capim), and an integrated card/PIX payment terminal (Maquininha Capim). Capim serves more than 6,000 dental clinics, has issued over R$450 million in credit, and raised a US$26.7M Series A co-led by Valor Capital and QED Investors. No public developer API or documentation surface is currently published.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/capim.png
layout: provider
modified: '2026-07-18'
name: Capim
nav: Providers
network: true
overview: 'Capim is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Tech, Fintech, Dental, and Buy Now Pay Later.


  Capim''s developer surface includes pricing, signup flow, engineering blog, support, and 8 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.14
      facet: regulatory
      mean: 19.5
      score: 11.9
      weight: 0.15
    base: 14.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.96
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 39.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 13.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/capim/capim-2026-07-25T204416.png
security:
- kind: domain-security
  name: Capim Domain Security
  slug: capim-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: capim
tags:
- Company
- Health Tech
- Fintech
- Dental
- Buy Now Pay Later
- Payments
- Software-as-a-Service
- Practice Management
- Lending
- Brazil
website: https://www.capim.com.br/
---
