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
  url: https://farmwise.io
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/farmwise
- group: commercial
  title: ''
  type: TermsOfService
  url: https://farmwise.io/assets/downloads/FarmwiseTOS_20240315.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://farmwise.io/assets/downloads/FarmWisePrivacyPolicy_20240315.pdf
- group: auth
  href: https://artifacts.apis.io/farmwise/security/farmwise-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/farmwise-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/farmwise/terms/farmwise-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/farmwise-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/farmwise/privacy/farmwise-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/farmwise-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/farmwise/eligibility/farmwise-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/farmwise-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/farmwise/ai-preferences/farmwise-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/farmwise-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/farmwise/data-license/farmwise-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/farmwise-data-license.yml
created: '2026-07-17'
description: FarmWise Labs is an agricultural technology company building AI-powered robotics for specialty crop farming. Its flagship product, Vulcan, is an intra-row weeder and precision cultivator that uses computer vision and machine learning to identify and mechanically remove weeds without herbicides, covering up to three acres per hour and saving growers an estimated $250+ per acre. The self-calibrating machine operates in all field conditions and receives over-the-air software updates. Founded in San Francisco and backed by GV (Google Ventures), FarmWise is added to the API Evangelist network as a company profile; it currently publishes no public API, developer portal, or specification surface.
image: https://farmwise.io/assets/images/farmwise.svg
layout: provider
modified: '2026-07-19'
name: Farmwise
nav: Providers
network: true
overview: Farmwise is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agriculture, AgTech, Robotics, and Artificial Intelligence.
random_paper: 22
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 11.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.91
  coverage:
    artifact_dirs: 9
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
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 10.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/farmwise/farmwise-2026-07-25T214230.png
security:
- kind: domain-security
  name: Farmwise Domain Security
  slug: farmwise-domain-security
  summary_line: TLSv1.2 · HSTS
slug: farmwise
tags:
- Company
- Agriculture
- AgTech
- Robotics
- Artificial Intelligence
- Computer Vision
- Automation
website: https://farmwise.io
---
