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
  url: https://www.westmag.com/
- group: company
  title: ''
  type: About
  url: https://westmag.com/#about
- group: company
  title: ''
  type: Careers
  url: https://westmag.com/careers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://westmag.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://westmag.com/terms
- group: company
  title: ''
  type: Twitter
  url: https://x.com/westmagco
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/116334022/
- group: agent
  href: https://artifacts.apis.io/westmag/llms/westmag-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/westmag-llms.txt
- group: auth
  href: https://artifacts.apis.io/westmag/security/westmag-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/westmag-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/westmag/terms/westmag-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/westmag-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/westmag/privacy/westmag-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/westmag-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/westmag/eligibility/westmag-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/westmag-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/westmag/ai-preferences/westmag-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/westmag-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/westmag/data-license/westmag-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/westmag-data-license.yml
created: '2026-07-17'
description: Western Magnetics (Westmag) designs and manufactures brushless DC (BLDC) drone motors and robot actuators in South San Francisco, California. Built and scaled in America and NDAA-compliant from day one, Westmag is a vertically integrated motor company spanning design, manufacturing, and supply chain — producing high-volume BLDC drone motors for Group 1, 2, and 3 UAS platforms (20-100mm stators, Kv 100-3,000, outrunner and inrunner) and integrated actuators for humanoid and mobile robots (torque 1-150Nm, 24-48V, gearing 6:1-12:1). Founded by David Hansen (CEO) and Jordan Sanders (COO) and backed by Andreessen Horowitz, Founders Fund, Lux Capital, Menlo Ventures, and NFDG. This is a hardware company; it currently exposes no public developer API surface.
image: https://www.westmag.com/westmag/logos/westmag-logo.svg
layout: provider
modified: '2026-07-21'
name: Westmag
nav: Providers
network: true
overview: Westmag is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hardware, Robotics, Drones, and Motors.
random_paper: 0
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 11.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.93
  coverage:
    artifact_dirs: 10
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
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 10.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/westmag/westmag-2026-09-02T170638.png
security:
- kind: domain-security
  name: Westmag Domain Security
  slug: westmag-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: westmag
tags:
- Company
- Hardware
- Robotics
- Drones
- Motors
- Actuators
- Manufacturing
- BLDC
- Defense
website: https://www.westmag.com/
---
