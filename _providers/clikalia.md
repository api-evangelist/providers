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
  href: https://artifacts.apis.io/clikalia/security/clikalia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clikalia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://clikalia.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.clikalia.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://clikalia.es/legal/terminos-y-condiciones-compraventa
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clikalia.es/legal/politica-de-privacidad
- group: operate
  title: ''
  type: Support
  url: https://clikalia.es/preguntas-frecuentes
- group: commercial
  href: https://artifacts.apis.io/clikalia/terms/clikalia-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clikalia-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clikalia/privacy/clikalia-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clikalia-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/clikalia/eligibility/clikalia-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clikalia-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/clikalia/ai-preferences/clikalia-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/clikalia-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/clikalia/data-license/clikalia-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/clikalia-data-license.yml
created: '2026-07-17'
description: 'Clikalia is a Spanish proptech founded in 2018 by Alister Moreno and Pablo Fernandez that operates an iBuyer model for residential real estate: it makes homeowners an instant purchase offer, can close a sale within days, then renovates and returns properties to the market in turnkey condition. The company pairs proprietary technology with a large operations team to digitize a historically slow home buying and selling process, and also offers mortgage brokerage (hipotecas) and renovation services (Studio by Clikalia). Backed by Fifth Wall and SoftBank Vision Fund, Clikalia operates across Spain, Portugal, France and Mexico. Clikalia does not publish a public developer API; this API Evangelist profile captures its public web, legal, and domain-security surface.'
image: https://public.clikaliaes.com/images3_0/home/metadata/Clikalia-home-la-casa-que-quieres.png
layout: provider
modified: '2026-07-18'
name: Clikalia
nav: Providers
network: true
overview: 'Clikalia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, PropTech, Real Estate, iBuyer, and Housing.


  Clikalia''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.78
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    - spain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
    - latin-america
  previous_composite: 11.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/clikalia/clikalia-2026-07-25T205624.png
security:
- kind: domain-security
  name: Clikalia Domain Security
  slug: clikalia-domain-security
  summary_line: TLSv1.3 · DMARC
slug: clikalia
tags:
- Company
- PropTech
- Real Estate
- iBuyer
- Housing
- Mortgage
- Renovation
- Spain
- Mexico
website: https://clikalia.com/
---
