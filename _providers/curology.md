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
  href: https://artifacts.apis.io/curology/security/curology-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/curology-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.curology.com
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.curology.com
- group: company
  title: ''
  type: Blog
  url: https://curology.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://curology.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://curology.com/terms/
- group: commercial
  href: https://artifacts.apis.io/curology/terms/curology-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/curology-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/curology/privacy/curology-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/curology-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/curology/eligibility/curology-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/curology-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/curology/ai-preferences/curology-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/curology-ai-preferences.yml
created: '2026-07-17'
description: Curology is a direct-to-consumer skincare and telehealth company founded in 2014 and based in San Francisco, California. It pairs online dermatology providers (dermatologists, nurse practitioners, and physician assistants) with custom-compounded prescription topical treatments for acne, anti-aging, and other skin concerns, delivered as a subscription. Care is delivered through a secure telemedicine platform where patients complete a skin assessment, upload photos, and receive a personalized formula plus ongoing provider messaging. Curology is a portfolio company of Forerunner Ventures and IVP. It operates as a consumer web and mobile product and does not publish a public developer API; this profile tracks the company as part of the API Evangelist health/telehealth network.
image: https://www.curology.com/static/core-og-image-55e7f0192272ae1ae8c10356a5d3b585.jpg
layout: provider
modified: '2026-07-18'
name: Curology
nav: Providers
network: true
overview: 'Curology is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Skincare, Dermatology, and Telehealth.


  Curology''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 12.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.67
  coverage:
    artifact_dirs: 8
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
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/curology/curology-2026-07-25T210945.png
security:
- kind: domain-security
  name: Curology Domain Security
  slug: curology-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: curology
tags:
- Company
- Health
- Skincare
- Dermatology
- Telehealth
- Subscription
- Consumer
website: https://www.curology.com
---
