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
  url: https://gabit.com
- group: company
  title: ''
  type: Blog
  url: https://www.gabit.com/blog
- group: operate
  title: ''
  type: Support
  url: mailto:care@gabit.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gabit.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gabit.com/terms-and-conditions
- group: agent
  href: https://artifacts.apis.io/gabit/llms/gabit-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gabit-llms.txt
- group: auth
  href: https://artifacts.apis.io/gabit/security/gabit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gabit-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/gabit/terms/gabit-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gabit-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gabit/privacy/gabit-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gabit-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gabit/eligibility/gabit-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gabit-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/gabit/ai-preferences/gabit-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/gabit-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/gabit/data-license/gabit-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gabit-data-license.yml
created: '2026-07-17'
description: Gabit is a one-stop health and wellness platform on a mission to add more healthy years to people's lives. Headquartered in Gurugram, India and founded in 2022 by Gaurav Gupta (ex-Zomato cofounder) and Arpana Shahi, Gabit treats health as an interconnected system across four pillars — fitness, nutrition, sleep, and mindfulness. Its consumer ecosystem spans the titanium Gabit Smart Ring, a smart body-composition scale, at-home Blood Work diagnostics, a continuous glucose monitor (CGM), the Sweden-born Näck nutrition supplement line, all-good-no-harm skincare, and coached Fitness & Nutrition Plans — all unified in the Gabit app, which tracks 150+ biomarkers and includes the free PEP AI health coach. India is the primary market, with Ring-only storefronts in the UAE and UK and an informational US/global page.
image: https://cdn.prod.gabit.com/ring/graphite-black-dummy-sku-new.jpg
layout: provider
modified: '2026-07-19'
name: Gabit
nav: Providers
network: true
overview: 'Gabit is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Wellness, Wearables, and Smart Ring.


  Gabit''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 11.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.07
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 10.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gabit/gabit-2026-07-25T215351.png
security:
- kind: domain-security
  name: Gabit Domain Security
  slug: gabit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gabit
tags:
- Company
- Health
- Wellness
- Wearables
- Smart Ring
- Fitness
- Nutrition
- Sleep
- Longevity
- Consumer Health
- Health Tracking
- Digital Health
website: https://gabit.com
---
