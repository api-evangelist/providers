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
  type: Blog
  url: https://www.bosonmotors.com/blog/
- group: auth
  href: https://artifacts.apis.io/boson-motors/security/boson-motors-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/boson-motors-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bosonmotors.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bosonrobotics
- group: operate
  title: ''
  type: Support
  url: https://www.bosonmotors.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bosonmotors.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bosonmotors.com/privacy
- group: commercial
  href: https://artifacts.apis.io/boson-motors/terms/boson-motors-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/boson-motors-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/boson-motors/privacy/boson-motors-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/boson-motors-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/boson-motors/eligibility/boson-motors-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/boson-motors-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/boson-motors/ai-preferences/boson-motors-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/boson-motors-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/boson-motors/data-license/boson-motors-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/boson-motors-data-license.yml
created: '2026-07-17'
description: Boson Motors is an electric vehicle and robotics company founded in 2017, building a modular electric off-road utility vehicle (UTV) platform for agriculture, farm automation, and work applications. Its flagship LX40 is a user-serviceable, low-maintenance electric 4WD UTV that charges from a standard 110v outlet and accepts interchangeable work modules for spraying, hauling, and crew transport. The company operates engineering and production out of Tada, Andhra Pradesh, India, with a strategic base in Fremont, California, and maintains a robotics arm (Boson Robotics) focused on autonomous and agricultural automation. Boson Motors is a Techstars-backed portfolio company. As of this profile it publishes a consumer marketing and reservation site with no public developer program, API, SDK, or developer documentation; its public engineering footprint is a GitHub organization of ROS/robotics libraries. This profile is maintained as an API Evangelist network lead and enrichment target.
image: https://www.bosonmotors.com/__l5e/assets-v1/f6bc0d9a-dae5-4dff-86ce-d635e9c9119f/og-image.png
layout: provider
modified: '2026-10-06'
name: Boson Motors
nav: Providers
network: true
overview: 'Boson Motors is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Electric Vehicles, Robotics, Automotive, and Agriculture.


  Boson Motors'' developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 6.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 8.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.95
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 6.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/boson-motors/boson-motors-2026-07-25T203633.png
security:
- kind: domain-security
  name: Boson Motors Domain Security
  slug: boson-motors-domain-security
  summary_line: TLSv1.3 · HSTS
slug: boson-motors
tags:
- Company
- Electric Vehicles
- Robotics
- Automotive
- Agriculture
- Automation
- Manufacturing
- Off-Road
website: https://bosonmotors.com/
---
