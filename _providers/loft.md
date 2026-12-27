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
  type: BlogRSS
  url: https://portal.loft.com.br/feed/
- group: auth
  href: https://artifacts.apis.io/loft/security/loft-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/loft-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://loft.com.br
- group: start
  title: ''
  type: Portal
  url: https://portal.loft.com.br/
- group: operate
  title: ''
  type: Support
  url: https://ajuda.loft.com.br/s/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://loft.com.br/institucional/termos-e-condicoes-de-uso
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://loft.com.br/institucional/politica-de-privacidade
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/loft-br
- group: commercial
  href: https://artifacts.apis.io/loft/terms/loft-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/loft-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/loft/privacy/loft-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/loft-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/loft/eligibility/loft-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/loft-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/loft/ai-preferences/loft-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/loft-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/loft/data-license/loft-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/loft-data-license.yml
created: '2026-07-17'
description: Loft is a Brazilian real estate technology (proptech) company founded in 2018 and headquartered in Sao Paulo. It operates a marketplace for buying, selling, and renting residential property alongside a broad platform of software and financial services for the real estate sector, including a CRM and property-management tools for agencies, digital proposals and e-signatures, lead generation, rental administration, and fintech products such as rental guarantees (Fianca Aluguel), home financing, credit with property collateral, and residential and commercial insurance. Backed by a16z, QED Investors, Fifth Wall, D1 Capital, Thrive Capital, and Baillie Gifford, Loft is a market leader in Brazil's real estate fintech space. Loft does not publish a public developer API, OpenAPI definitions, or client SDKs; its GitHub organization (loft-br) hosts internal engineering and data-science tooling.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/loft.png
layout: provider
modified: '2026-10-06'
name: Loft
nav: Providers
network: true
overview: 'Loft is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, PropTech, Fintech, and Marketplace.


  Loft''s developer surface includes developer portal, support, and 11 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 15.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.86
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 14.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/loft/loft-2026-07-25T225447.png
security:
- kind: domain-security
  name: Loft Domain Security
  slug: loft-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: loft
tags:
- Company
- Real Estate
- PropTech
- Fintech
- Marketplace
- Brazil
- Property Management
- CRM
website: https://loft.com.br
---
