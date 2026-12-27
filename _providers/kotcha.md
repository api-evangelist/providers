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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/kotcha/security/kotcha-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kotcha-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kotcha.com/
- group: operate
  title: ''
  type: Support
  url: mailto:support@kotcha.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kotcha.com/en/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kotcha.com/en/privacy-policy
- group: company
  title: ''
  type: About
  url: https://www.kotcha.com/en/our-story
- group: company
  title: ''
  type: Partners
  url: https://www.kotcha.com/en/partnership
- group: company
  title: ''
  type: Press
  url: https://drive.google.com/drive/folders/1_Dc4bCirc8qc6YDSHdYUAtXXvk1evLI8
- group: other
  title: ''
  type: Downloads
  url: https://kotcha.go.link/1VEPz
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kotcha-running
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/kotcha.run/
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/people/Kotcha/61580625827349/
- group: agent
  href: https://artifacts.apis.io/kotcha/llms/kotcha-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kotcha-llms.txt
- group: commercial
  href: https://artifacts.apis.io/kotcha/plans/kotcha-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kotcha-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/kotcha/terms/kotcha-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kotcha-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kotcha/privacy/kotcha-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kotcha-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kotcha/eligibility/kotcha-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kotcha-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/kotcha/ai-preferences/kotcha-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/kotcha-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/kotcha/data-license/kotcha-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kotcha-data-license.yml
coverage:
  checked: '2026-08-17'
  detail: Kotcha is a consumer iOS/Android running-coach subscription from PACEUP SAS with no developer program at all — the marketing site has no /docs, /developers or /api route, api.kotcha.com and developer.kotcha.com are NXDOMAIN, and its Terms & Conditions section 6 explicitly prohibit "accessing services through unauthorized means or automated methods".
  evidence:
  - status: 404
    url: https://www.kotcha.com/openapi.json
  - status: 404
    url: https://www.kotcha.com/.well-known/agent-card.json
  - status: 200
    url: https://www.kotcha.com/en/terms-and-conditions
  reason: no-developer-program
  state: none
created: '2026-08-17'
description: Kotcha is a consumer running-coaching mobile application operated by PACEUP SAS, a French company based in Paris, and co-founded with marathon world-record holder Eliud Kipchoge and the NN Running Team. The app generates personalized, adaptive training plans for 5K, 10K, half-marathon and marathon distances, delivered through a conversational AI coach that adapts to completed workouts, and it imports activity and health data from Strava, Garmin Connect, Apple, Coros and Huawei wearables. Kotcha raised EUR 3.5M in October 2025 in a round led by Racine2, operated by Serena and makesense. Kotcha is a consumer subscription product distributed through the Apple App Store and Google Play; it publishes no developer portal, no API documentation and no machine-readable API contract, and its terms of service explicitly prohibit automated access to the service. This profile records that absence rather than an API surface.
image: https://www.kotcha.com/favicon.png
layout: provider
modified: '2026-08-17'
name: Kotcha
nav: Providers
network: true
overview: 'Kotcha is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sporttech, Running, Fitness, and Health.


  Kotcha''s developer surface includes support and 18 more developer resources.'
plans:
- name: Kotcha Plans Pricing
  plan_count: 0
  slug: kotcha-plans-pricing
random_paper: 34
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 12.1
      score: 8.2
      weight: 0.15
    base: 13.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.45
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
    developer_ergonomics: 4.7
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 12.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kotcha/kotcha-2026-09-02T150142.png
security:
- kind: domain-security
  name: Kotcha Domain Security
  slug: kotcha-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kotcha
tags:
- Company
- Sporttech
- Running
- Fitness
- Health
- Coaching
- Artificial Intelligence
- Mobile App
- Wearables
- Consumer
website: https://www.kotcha.com/
---
