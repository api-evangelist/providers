---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/planetspark/security/planetspark-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/planetspark-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.planetspark.in/
- group: company
  title: ''
  type: Blog
  url: https://www.planetspark.in/blogs
- group: operate
  title: ''
  type: Support
  url: https://www.planetspark.in/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.planetspark.in/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.planetspark.in/privacy
- group: start
  title: ''
  type: Login
  url: https://www.planetspark.in/account/sign_in
- group: commercial
  href: https://artifacts.apis.io/planetspark/plans/planetspark-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/planetspark-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/planetspark/rate-limits/planetspark-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/planetspark-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/planetspark/llms/planetspark-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/planetspark-llms.txt
- group: commercial
  href: https://artifacts.apis.io/planetspark/terms/planetspark-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/planetspark-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/planetspark/privacy/planetspark-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/planetspark-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/planetspark/eligibility/planetspark-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/planetspark-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/planetspark/ai-preferences/planetspark-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/planetspark-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/planetspark/data-license/planetspark-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/planetspark-data-license.yml
coverage:
  checked: '2026-08-26'
  detail: PlanetSpark sells live 1:1 tutoring subscriptions direct to parents and has no developer programme at all — /developers, /api, /openapi.json, /graphql and every /.well-known/ path 404 on both www.planetspark.in and the wildcard api.planetspark.in, which answers with the same marketing SPA rather than an API.
  evidence:
  - status: 404
    url: https://www.planetspark.in/developers
  - status: 404
    url: https://www.planetspark.in/openapi.json
  - status: 404
    url: https://api.planetspark.in/openapi.json
  - status: 404
    url: https://www.planetspark.in/.well-known/agent-card.json
  - status: 404
    url: https://api.planetspark.in/graphql
  reason: no-developer-program
  state: none
created: '2026-08-26'
description: PlanetSpark is an Indian education-technology company headquartered in Gurugram, founded in 2017 by Kunal Malik and Maneesh Dhooper, that delivers live 1:1 online classes in public speaking, spoken English, creative writing, grammar, debating and vlogging to K-8 learners, along with mental and Vedic mathematics, abacus and school-excellence programmes, plus communication courses for working professionals. It sells directly to parents and learners through www.planetspark.in as a consumer subscription; it operates no public developer programme, publishes no API documentation or machine-readable contract, and its only external integration surface is an affiliate registration programme.
image: https://cdn.planetspark.in/images/planetspark-logo-po.png
layout: provider
modified: '2026-08-26'
name: PlanetSpark
nav: Providers
network: true
overview: 'PlanetSpark is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, E-Learning, and Tutoring.


  PlanetSpark''s developer surface includes engineering blog, support, and 13 more developer resources.'
plans:
- name: PlanetSpark Plans Pricing
  plan_count: 0
  slug: planetspark-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: PlanetSpark Rate Limits
  slug: planetspark-rate-limits
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 18.4
      score: 8.5
      weight: 0.15
    base: 15.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.98
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 14.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/planetspark/planetspark-2026-09-02T151412.png
security:
- kind: domain-security
  name: PlanetSpark Domain Security
  slug: planetspark-domain-security
  summary_line: TLSv1.3 · DMARC
slug: planetspark
tags:
- Company
- Education
- EdTech
- E-Learning
- Tutoring
- Public Speaking
- English Language
- Mathematics
- Consumer
- India
website: https://www.planetspark.in/
---
