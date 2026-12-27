---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: Soil-carbon program that enrolls growers, captures on-farm management practice data, and uses Indigo's MRV engine to quantify and verify soil organic-carbon outcomes that are sold as carbon credits to
  name: Carbon by Indigo
  slug: carbon-program
- description: Scope-3 supply-chain program for consumer goods and biofuel companies. Designs and runs grower programs aligned with the GHG Protocol, collects and verifies field-level data via Indigo's MRV engine, a
  name: Source by Indigo
  slug: source
- description: Indigo's portfolio of microbial seed and foliar treatments, sold to growers and ag retailers. Product line, not an API; included so the apis.yml reflects Indigo's complete commercial surface.
  name: biotrinsic Microbial Treatments
  slug: biotrinsic
- description: On-farm seed-treatment application hardware used to apply biotrinsic products to seed prior to planting. Hardware product, not an API.
  name: CLIPS Seed-Treatment Device
  slug: clips-device
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/indigo-ag/hosts/indigo-ag-hosts.yml
  title: ''
  type: Hosts
  url: hosts/indigo-ag-hosts.yml
- group: other
  href: https://artifacts.apis.io/indigo-ag/vendors/indigo-ag-vendors.yml
  title: ''
  type: Vendors
  url: vendors/indigo-ag-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.indigoag.com/about/leadership
- group: commercial
  href: https://artifacts.apis.io/indigo-ag/plans/indigo-ag-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/indigo-ag-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/indigo-ag/rate-limits/indigo-ag-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/indigo-ag-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/indigo-ag/finops/indigo-ag-finops.yml
  title: ''
  type: FinOps
  url: finops/indigo-ag-finops.yml
- group: auth
  href: https://artifacts.apis.io/indigo-ag/security/indigo-ag-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/indigo-ag-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.indigoag.com/
- group: other
  title: ''
  type: GrowerApp
  url: https://app.indigoag.com/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/indigo-ag
- group: company
  title: ''
  type: News
  url: https://www.indigoag.com/news
- group: company
  title: ''
  type: Blog
  url: https://www.indigoag.com/blog
- group: operate
  title: ''
  type: Contact
  url: https://www.indigoag.com/contact
- group: start
  title: ''
  type: Login
  url: https://www.indigoag.com/log-in
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.indigoag.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.indigoag.com/terms-of-use
- group: commercial
  href: https://artifacts.apis.io/indigo-ag/terms/indigo-ag-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/indigo-ag-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/indigo-ag/privacy/indigo-ag-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/indigo-ag-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/indigo-ag/eligibility/indigo-ag-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/indigo-ag-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/indigo-ag/ai-preferences/indigo-ag-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/indigo-ag-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/indigo-ag/data-license/indigo-ag-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/indigo-ag-data-license.yml
coverage:
  checked: '2026-10-20'
  detail: indigoag.com links no developer portal or docs host; api.indigoag.com does not resolve, www.indigoag.com/llms.txt is 404, and app.indigoag.com is a grower login app, with partner integrations arranged directly.
  evidence:
  - status: 200
    url: https://www.indigoag.com/
  - status: 404
    url: https://www.indigoag.com/llms.txt
  - status: 307
    url: https://app.indigoag.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-05-23'
description: 'Indigo Agriculture is a Boston-based agriculture-technology company combining microbial seed and foliar treatments (biotrinsic) and on-farm seed treatment hardware (CLIPS) with two large supply-chain programs: Carbon by Indigo, a soil-carbon program that pays growers for verified carbon credits using Indigo''s proprietary measurement, reporting, and verification (MRV) stack; and Source by Indigo, a Scope-3 program that connects consumer-goods buyers to sustainably grown crops with greenhouse-gas, water, and low-carbon-biofuel outcome reporting. Indigo does not publish a public developer portal; partner and supply-chain integrations are negotiated directly through their team.'
finops:
- has_sources: false
  method: generated
  name: Indigo Agriculture Finops
  primary_unit: ''
  service_category: API
  slug: indigo-ag-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/indigo-ag.png
layout: provider
modified: '2026-10-20'
name: Indigo Agriculture
nav: Providers
network: true
overview: 'Indigo Agriculture is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Agriculture, AgTech, Microbials, Soil Carbon, and MRV.


  Indigo Agriculture''s developer surface includes GitHub presence, product news, engineering blog, and 18 more developer resources.'
plans:
- name: Indigo Agriculture Plans Pricing
  plan_count: 1
  slug: indigo-ag-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 2
  name: Indigo Agriculture Rate Limits
  slug: indigo-ag-rate-limits
score:
  band: emerging
  composite: 17.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 18.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.73
  coverage:
    artifact_dirs: 17
    catalog_earned: 44.0
    catalog_earned_first_party: 0.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 75.0
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 17.7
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
screenshot: https://apis.io/screenshots/indigo-ag/indigo-ag-2026-06-20T183318.png
security:
- kind: domain-security
  name: Indigo Agriculture Domain Security
  slug: indigo-ag-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: indigo-ag
tags:
- Agriculture
- AgTech
- Microbials
- Soil Carbon
- MRV
- Scope 3
- Sustainability
website: https://www.indigoag.com/
---
