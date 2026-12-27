---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
- group: company
  title: ''
  type: Website
  url: https://avision.io
- group: other
  title: ''
  type: Products
  url: https://avision.io/products/
- group: commercial
  title: ''
  type: Pricing
  url: https://avision.io/pricing/
- group: company
  title: ''
  type: Blog
  url: https://avision.io/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://avision.io/feed/
- group: operate
  title: ''
  type: Support
  url: https://help.avision.io
- group: start
  title: ''
  type: SignUp
  url: https://app.avision.io/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://avision.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://avision.io/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/avision/plans/avision-plans.yml
  title: ''
  type: Plans
  url: plans/avision-plans.yml
- group: auth
  href: https://artifacts.apis.io/avision/security/avision-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/avision-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/avision/terms/avision-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/avision-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/avision/privacy/avision-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/avision-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/avision/eligibility/avision-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/avision-eligibility.yml
created: '2026-07-17'
description: Avision is airspace infrastructure for drone and Advanced Air Mobility operations. The platform delivers FAA airspace services — LAANC flight authorizations, B4UFLY airspace awareness, TFRs, NOTAMs, and advisory information — alongside UTM / U-space coordination and prioritization for safely integrating uncrewed aircraft into national airspace. Avision serves commercial Part 107 pilots, recreational (Section 44809) flyers, public-safety and first-responder agencies, airports, and critical-infrastructure operators through web and mobile apps, with a flexible REST API integration offered to enterprise customers and drone manufacturers. The company holds an FAA LOA for BVLOS operations and has completed a UTM production rollout in Switzerland.
image: https://avision.io/wp-content/uploads/2022/05/Avision_LAANC-2.png
layout: provider
modified: '2026-07-18'
name: Avision
nav: Providers
network: true
overview: 'Avision is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Drones, UAS, UTM, and U-space.


  Avision''s developer surface includes pricing, engineering blog, support, signup flow, and 10 more developer resources.'
plans:
- name: Avision Plans
  plan_count: 3
  slug: avision-plans
random_paper: 1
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
    uncapped: 17.74
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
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
screenshot: https://apis.io/screenshots/avision/avision-2026-07-25T201942.png
security:
- kind: domain-security
  name: Avision Domain Security
  slug: avision-domain-security
  summary_line: TLSv1.3 · DMARC
slug: avision
tags:
- Company
- Drones
- UAS
- UTM
- U-space
- Airspace
- LAANC
- B4UFLY
- FAA
- Aviation
- Public Safety
- Advanced Air Mobility
- BVLOS
website: https://avision.io
---
