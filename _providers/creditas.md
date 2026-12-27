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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/creditas/security/creditas-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/creditas-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.creditas.com
- group: company
  title: ''
  type: About
  url: https://www.creditas.com/quem-somos
- group: company
  title: ''
  type: Blog
  url: https://www.creditas.com/exponencial/
- group: operate
  title: ''
  type: Support
  url: https://www.creditas.com/canais-de-atendimento
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.creditas.com/legal/termos-condicoes
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.creditas.com/legal/politica-privacidade
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Creditas
- group: agent
  href: https://artifacts.apis.io/creditas/llms/creditas-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/creditas-llms.txt
- group: commercial
  href: https://artifacts.apis.io/creditas/terms/creditas-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/creditas-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/creditas/eligibility/creditas-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/creditas-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/creditas/ai-preferences/creditas-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/creditas-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/creditas/data-license/creditas-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/creditas-data-license.yml
created: '2026-07-17'
description: Creditas is a Brazilian digital lending fintech founded in 2012 and headquartered in Sao Paulo, operating in Brazil and Mexico. It provides secured consumer credit - loans backed by real estate (home equity) and vehicles, plus private payroll (consignado privado) loans - alongside auto insurance, multi-bank real estate and vehicle financing, and a corporate benefits platform (salary advance, flexible-benefits cards, and financial education). Regulated by the Banco Central do Brasil, Creditas has originated over R$12 billion in credit. It is backed by QED Investors and the SoftBank Vision Fund. No public developer API program or OpenAPI has been identified; this profile captures the company public identity, its published llms.txt, and its domain security posture.
image: https://images.ctfassets.net/n3x4bsh5l2so/1HmeS6eXTudm2vvxDAxGBt/6c5a15b384c9bcacb7f14c9447aec8f7/creditas-garantia-proximo-passo.jpg
layout: provider
modified: '2026-07-18'
name: Creditas
nav: Providers
network: true
overview: 'Creditas is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Credit, Fintech, Lending, and Brazil.


  Creditas'' developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.19
      facet: regulatory
      mean: 16.6
      score: 8.7
      weight: 0.15
    base: 13.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.92
  coverage:
    artifact_dirs: 11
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
  previous_composite: 11.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/creditas/creditas-2026-07-25T210718.png
security:
- kind: domain-security
  name: Creditas Domain Security
  slug: creditas-domain-security
  summary_line: TLSv1.3 · DMARC
slug: creditas
tags:
- Company
- Credit
- Fintech
- Lending
- Brazil
- Insurance
- Financial Services
- Payroll Loans
website: https://www.creditas.com
---
