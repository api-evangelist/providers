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
  href: https://artifacts.apis.io/fetcherr/security/fetcherr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fetcherr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fetcherr.io/
- group: company
  title: ''
  type: Blog
  url: https://www.fetcherr.io/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fetcherr.io/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fetcherr.io/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fetcherr
- group: commercial
  href: https://artifacts.apis.io/fetcherr/terms/fetcherr-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fetcherr-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fetcherr/privacy/fetcherr-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fetcherr-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fetcherr/eligibility/fetcherr-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fetcherr-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fetcherr/ai-preferences/fetcherr-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fetcherr-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/fetcherr/data-license/fetcherr-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fetcherr-data-license.yml
created: '2026-07-17'
description: Fetcherr is an Israel-based AI technology company (founded 2019, Netanya) building generative-AI decision systems for the aviation industry. Its core is the Large Market Model (LMM), a generative model trained on internal airline data plus external signals (competitor prices, demand, weather, events, economic indicators) to forecast markets and drive real-time business decisions. Fetcherr productizes the LMM as a Generative Pricing Engine (GPE) for dynamic airline pricing and as ALPHA, a cloud-based retailing and inventory-management platform that integrates with existing airline PSS and legacy infrastructure. Customers include Delta, Virgin Atlantic, WestJet, Azul, and Viva Aerobus. Fetcherr is an enterprise B2B vendor and does not publish a public developer portal, API documentation, SDKs, or self-serve credentials; integration is delivered directly to airline customers. Added to the API Evangelist network as a battery-ventures portfolio company.
image: https://cdn.prod.website-files.com/66599e57dce755fa4d35ed57/668a18f1d62e8d9e6894cb2d_Fetcherr%20Opengraph.webp
layout: provider
modified: '2026-07-19'
name: Fetcherr
nav: Providers
network: true
overview: 'Fetcherr is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Machine Learning, Aviation, and Airlines.


  Fetcherr''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.03
      facet: regulatory
      mean: 17.9
      score: 11.0
      weight: 0.15
    base: 13.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.97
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - israel
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 12.0
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fetcherr/fetcherr-2026-07-25T214405.png
security:
- kind: domain-security
  name: Fetcherr Domain Security
  slug: fetcherr-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: fetcherr
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Aviation
- Airlines
- Dynamic Pricing
- Revenue Management
- Generative AI
- Travel
- Pricing
website: https://www.fetcherr.io/
---
