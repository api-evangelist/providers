---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/alude/plans/alude-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/alude-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/alude/llms/alude-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alude-llms.txt
- group: other
  href: https://artifacts.apis.io/alude/hosts/alude-hosts.yml
  title: ''
  type: Hosts
  url: hosts/alude-hosts.yml
- group: other
  href: https://artifacts.apis.io/alude/vendors/alude-vendors.yml
  title: ''
  type: Vendors
  url: vendors/alude-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.alude.com.br/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/alude
- group: auth
  href: https://artifacts.apis.io/alude/security/alude-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alude-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.alude.com.br/
- group: start
  title: ''
  type: SignUp
  url: https://app.alude.com.br
- group: start
  title: ''
  type: Login
  url: https://app.alude.com.br
- group: commercial
  title: ''
  type: Pricing
  url: https://www.alude.com.br/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.alude.com.br/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.alude.com.br/termos-de-uso-de-politica-de-privacidade-e-de-tratamento-de-dados-pessoais.pdf
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.alude.com.br/termos-de-uso-de-politica-de-privacidade-e-de-tratamento-de-dados-pessoais.pdf
- group: commercial
  href: https://artifacts.apis.io/alude/terms/alude-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/alude-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/alude/privacy/alude-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/alude-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/alude/eligibility/alude-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/alude-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/alude/ai-preferences/alude-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/alude-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/alude/data-license/alude-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/alude-data-license.yml
coverage:
  checked: '2026-12-12'
  detail: Alude's public website and known hosts provide no API documentation or spec endpoints.
  evidence:
  - status: 404
    url: https://api.com.br/openapi.json
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Alude is a Brazilian proptech (real estate technology) SaaS platform that digitizes the day-to-day operations of imobiliárias (real estate agencies), brokers, and property managers. Serving more than 20,000 agencies, the platform bundles rental management with automated payment collection and reporting, instant CPF/CNPJ tenant background screening (análise de ficha), legally valid electronic signatures without digital certificates, fast fire-insurance (seguro incêndio) issuance, automated property capture and lead generation, and capitalization bonds as an alternative to traditional rental deposits. Alude is LGPD-compliant, free to try without a credit card, and backed by Ribbit Capital, Y Combinator, Global Founders Capital, and MAYA Capital. It operates as an end-to-end web application rather than a public API-first product; no developer portal, OpenAPI, or public API surface was found during enrichment.
image: https://cdn.sanity.io/images/68gmuo7j/landing_page/36d11cb4cee1c9d002e42c9f8a0fe5c4129f3335-89x18.svg
layout: provider
modified: '2026-07-17'
name: Alude
nav: Providers
network: true
overview: 'Alude is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, PropTech, Software-as-a-Service, and Property Management.


  Alude''s developer surface includes support, signup flow, pricing, engineering blog, and 15 more developer resources.'
plans:
- name: Alude Plans Pricing
  plan_count: 3
  slug: alude-plans-pricing
random_paper: 3
score:
  band: emerging
  composite: 19.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 16.6
      score: 10.4
      weight: 0.15
    base: 20.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.83
  coverage:
    artifact_dirs: 22
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 19.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 10.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/alude/alude-2026-07-25T195855.png
security:
- kind: domain-security
  name: Alude Domain Security
  slug: alude-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: alude
tags:
- Company
- Real Estate
- PropTech
- Software-as-a-Service
- Property Management
- Rental Management
- E-Signature
- Insurance
- Brazil
- Fintech
website: https://www.alude.com.br/
---
