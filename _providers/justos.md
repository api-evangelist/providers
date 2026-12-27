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
  url: https://www.justos.com.br
- group: company
  title: ''
  type: About
  url: https://www.justos.com.br/sobre
- group: company
  title: ''
  type: Blog
  url: https://www.justos.com.br/blog
- group: operate
  title: ''
  type: Support
  url: https://justosseguros.zendesk.com/hc/pt-br
- group: start
  title: ''
  type: SignUp
  url: https://corretores.justos.com.br/cadastro
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.justos.com.br/termos-de-uso
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.justos.com.br/legal-privacy
- group: auth
  href: https://artifacts.apis.io/justos/security/justos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/justos-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/justos/llms/justos-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/justos-llms.txt
- group: commercial
  href: https://artifacts.apis.io/justos/terms/justos-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/justos-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/justos/privacy/justos-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/justos-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/justos/eligibility/justos-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/justos-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/justos/data-license/justos-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/justos-data-license.yml
created: '2026-07-17'
description: Justos is a Brazilian digital auto insurance insurtech founded in 2020 and headquartered in Barueri, São Paulo. Operating as a managing general agent (MGA), Justos uses smartphone-collected driving data (telematics) to reward safe drivers with lower, usage-based pricing — advertised as up to 30% cheaper than traditional plans — plus weekly bonuses and perks like gas vouchers, maintenance, and ride credits. Its products are distributed digitally through a consumer mobile app and a broker (corretor) portal, with claims tracked in-app and 24/7 support. Backed by Ribbit Capital, Kaszek, SoftBank Latin America and GGV; its auto insurance is underwritten by Companhia Excelsior de Seguros (SUSEP code 05690). No public developer API, OpenAPI, or developer portal is published at this time.
image: https://cdn.prod.website-files.com/63bdbbd2c764e85f370a866e/65b2d4926bde9edb1bee3101_whatsapp_preview.png
layout: provider
modified: '2026-07-19'
name: Justos
nav: Providers
network: true
overview: 'Justos is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurtech, Insurance, Auto Insurance, and Telematics.


  Justos'' developer surface includes engineering blog, support, signup flow, and 10 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.89
      facet: regulatory
      mean: 16.6
      score: 10.7
      weight: 0.15
    base: 12.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.02
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 12.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/justos/justos-2026-07-25T223342.png
security:
- kind: domain-security
  name: Justos Domain Security
  slug: justos-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: justos
tags:
- Company
- Insurtech
- Insurance
- Auto Insurance
- Telematics
- Usage-Based Insurance
- Brazil
- MGA
website: https://www.justos.com.br
---
