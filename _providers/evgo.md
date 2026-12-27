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
api_count: 2
apis:
- description: The EVgo Inside partner integration API allows third-party apps — including automaker head units, fleet management platforms, and mobile apps — to embed EVgo's full charging workflow. Capabilities inc
  name: EVgo Inside API
  slug: evgo-inside-api
- description: The PlugShare Charging Stations API, operated by EVgo (which acquired Recargo/PlugShare in 2021), provides deep and comprehensive public charging location data drawn from charge point operators, indus
  name: PlugShare Station Data API
  slug: plugshare-station-data-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/evgo/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/evgo/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/evgo/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: auth
  href: https://artifacts.apis.io/evgo/security/evgo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evgo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.evgo.com/
- group: company
  title: ''
  type: Blog
  url: https://www.evgo.com/blog/
- group: operate
  title: ''
  type: PressReleases
  url: https://www.evgo.com/news/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.evgo.com/pricing/
- group: operate
  title: ''
  type: Support
  url: https://helpcenter.evgo.com/hc/en-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.evgo.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.evgo.com/privacy-policy/
- group: operate
  title: ''
  type: Contact
  url: https://www.evgo.com/company/contact/
- group: operate
  title: ''
  type: StatusPage
  url: https://www.evgo.com/support/faq/
- group: operate
  title: ''
  type: HelpCenter
  url: https://helpcenter.evgo.com/hc/en-us
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/evgo/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/evgonetwork
- group: build
  title: ''
  type: GitHub
  url: https://github.com/evgo
- group: commercial
  href: https://artifacts.apis.io/evgo/terms/evgo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/evgo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/evgo/privacy/evgo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/evgo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/evgo/eligibility/evgo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/evgo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/evgo/ai-preferences/evgo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/evgo-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/evgo/data-license/evgo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/evgo-data-license.yml
created: '2026-06-13'
description: EVgo is one of the largest public DC fast charging networks in the United States, operating over 1,100 fast charging locations across 47 states. EVgo provides REST APIs through its EVgo Inside partner integration platform, enabling automakers, fleet operators, and app developers to embed charging station discovery, real-time availability, session initiation, account creation, and payment processing directly into their own branded experiences. Charging station data is also served via the PlugShare API, which EVgo owns and operates.
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/evgo.png
jsonld:
- class_count: 0
  name: Apis Context
  property_count: 0
  slug: apis
layout: provider
modified: '2026-06-13'
name: EVgo
nav: Providers
network: true
overview: 'EVgo is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Electric Vehicles, EV Charging, Charging Stations, Energy, and Transportation.


  The EVgo catalog on APIs.io includes 1 JSON-LD context.


  EVgo''s developer surface includes engineering blog, pricing, support, GitHub presence, and 18 more developer resources.'
plans:
- name: Plans
  plan_count: 6
  slug: plans
random_paper: 33
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
score:
  band: emerging
  composite: 19.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 13.2
      score: 8.9
      weight: 0.15
    base: 20.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.49
  coverage:
    artifact_dirs: 14
    catalog_earned: 45.0
    catalog_earned_first_party: 0.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 7.9
    developer_ergonomics: 15.1
    discoverability: 67.9
    operational_transparency: 11.9
  previous_composite: 19.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/evgo/evgo-2026-10-11T104333.png
security:
- kind: domain-security
  name: EVgo Domain Security
  slug: evgo-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: evgo
tags:
- Electric Vehicles
- EV Charging
- Charging Stations
- Energy
- Transportation
- Mobility
website: https://www.evgo.com/
---
