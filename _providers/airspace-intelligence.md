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
  href: https://artifacts.apis.io/airspace-intelligence/security/airspace-intelligence-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/airspace-intelligence-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/airspace-intelligence/llms/airspace-intelligence-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/airspace-intelligence-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.airspace-intelligence.com/
- group: company
  title: ''
  type: Blog
  url: https://www.airspace-intelligence.com/newsroom
- group: operate
  title: ''
  type: Support
  url: https://www.airspace-intelligence.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.airspace-intelligence.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.airspace-intelligence.com/privacy-policy
- group: company
  title: ''
  type: About
  url: https://www.airspace-intelligence.com/company
- group: company
  title: ''
  type: Careers
  url: https://www.airspace-intelligence.com/careers
- group: operate
  title: ''
  type: Contact
  url: https://www.airspace-intelligence.com/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/airspace-intelligence
- group: commercial
  href: https://artifacts.apis.io/airspace-intelligence/terms/airspace-intelligence-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/airspace-intelligence-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/airspace-intelligence/privacy/airspace-intelligence-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/airspace-intelligence-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/airspace-intelligence/eligibility/airspace-intelligence-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/airspace-intelligence-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/airspace-intelligence/ai-preferences/airspace-intelligence-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/airspace-intelligence-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/airspace-intelligence/data-license/airspace-intelligence-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/airspace-intelligence-data-license.yml
created: '2026-07-17'
description: Air Space Intelligence (ASI) builds AI software for mission-critical, geospatial operations across aviation, defense, logistics, and energy. Its Prescience platform fuses data, models operational domains, runs predictive simulations, and optimizes complex operations in real time — spanning airline operations, air traffic management, global logistics, defense (space, air, land, sea), and energy grids. ASI holds an $875M FAA contract to help modernize the U.S. National Airspace System and works with partners including Alaska Airlines, National Grid, and the U.S. Air Force. As of this profile the company publishes no public developer API, OpenAPI specification, or developer portal.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/airspace-intelligence.png
layout: provider
modified: '2026-08-08'
name: Airspace Intelligence
nav: Providers
network: true
overview: 'Airspace Intelligence is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Aviation, Air Traffic Management, and Defense.


  Airspace Intelligence''s developer surface includes engineering blog, support, and 14 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 13.2
      score: 7.6
      weight: 0.15
    base: 13.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.48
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 7.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/airspace-intelligence/airspace-intelligence-2026-07-25T195435.png
security:
- kind: domain-security
  name: Airspace Intelligence Domain Security
  slug: airspace-intelligence-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: airspace-intelligence
tags:
- Company
- Artificial Intelligence
- Aviation
- Air Traffic Management
- Defense
- Logistics
- Optimization
- Energy
- Aerospace
website: https://www.airspace-intelligence.com/
---
