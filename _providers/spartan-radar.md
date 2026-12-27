---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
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
- group: auth
  href: https://artifacts.apis.io/spartan-radar/security/spartan-radar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spartan-radar-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.spartanradar.com/
- group: company
  title: ''
  type: About
  url: https://www.spartanradar.com/about
- group: operate
  title: ''
  type: Contact
  url: https://www.spartanradar.com/contact
- group: company
  title: ''
  type: News
  url: https://www.spartanradar.com/about/news-media
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.spartanradar.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.spartanradar.com/terms-of-use
- group: commercial
  href: https://artifacts.apis.io/spartan-radar/plans/spartan-radar-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spartan-radar-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/spartan-radar/llms/spartan-radar-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spartan-radar-llms.txt
- group: commercial
  href: https://artifacts.apis.io/spartan-radar/terms/spartan-radar-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/spartan-radar-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/spartan-radar/privacy/spartan-radar-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/spartan-radar-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/spartan-radar/eligibility/spartan-radar-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/spartan-radar-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/spartan-radar/ai-preferences/spartan-radar-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/spartan-radar-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/spartan-radar/data-license/spartan-radar-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/spartan-radar-data-license.yml
coverage:
  checked: '2026-08-28'
  detail: Spartan Radar sells embedded radar perception software (Clarify) and a heavy-vehicle collision-avoidance system (Hoplo) to commercial-vehicle OEMs and fleets; its entire public surface is a seven-page Webflow marketing site whose only call to action is a contact form, and api./docs./developer.spartanradar.com do not resolve in DNS at all.
  evidence:
  - status: 200
    url: https://www.spartanradar.com/
  - status: 200
    url: https://www.spartanradar.com/software-solution
  - status: 404
    url: https://spartanradar.com/openapi.json
  - status: 404
    url: https://www.spartanradar.com/.well-known/agent-card.json
  - status: 404
    url: https://www.spartanradar.com/pricing
  - status: 0
    url: https://api.spartanradar.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-08-28'
description: Spartan Radar is an automotive radar software and sensing company, now operating as the radar technology brand of Pro-Vision Solutions, LLC following its 2025 acquisition. Its Clarify software applies proprietary digital signal processing and machine-learning perception to existing automotive radar sensors, raising resolution 3-8x on commodity silicon (ARM Cortex, Texas Instruments TDA4VM and AWR, NVIDIA Orin and DRIVE, NXP SAF85xx/SAF86xx) without new hardware, and its Hoplo product is a software-defined collision-avoidance and blind-spot warning system for commercial and heavy vehicles across mining, construction, material handling and logistics. Spartan sells to commercial-vehicle OEMs, Tier 1 suppliers and fleet operators as embedded software and hardware; it publishes no public developer program, API, SDK or machine-readable interface contract.
image: https://cdn.prod.website-files.com/64dd1fb693f80b411c6fb30b/69d3d0d6638a8e4ff84a994b_EndorserBrand_SpartanRadar_PV_Logo.png
layout: provider
modified: '2026-08-28'
name: Spartan Radar
nav: Providers
network: true
overview: 'Spartan Radar is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automotive, Radar, Sensors, and ADAS.


  Spartan Radar''s developer surface includes product news and 13 more developer resources.'
plans:
- name: Spartan Radar Plans Pricing
  plan_count: 0
  slug: spartan-radar-plans-pricing
random_paper: 8
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.43
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 11.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/spartan-radar/spartan-radar-2026-09-02T160338.png
security:
- kind: domain-security
  name: Spartan Radar Domain Security
  slug: spartan-radar-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: spartan-radar
tags:
- Company
- Automotive
- Radar
- Sensors
- ADAS
- Autonomous Vehicles
- Perception
- Signal Processing
- Commercial Vehicles
- Embedded Software
- Safety
website: https://www.spartanradar.com/
---
