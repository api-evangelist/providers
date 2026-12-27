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
  url: https://www.sensorum.ai
- group: company
  title: ''
  type: About
  url: https://www.sensorum.ai/about
- group: operate
  title: ''
  type: Support
  url: https://www.sensorum.ai/contact
- group: company
  title: ''
  type: Blog
  url: https://www.sensorum.ai/latest-updates
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sensorum.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sensorum.ai/terms-of-use
- group: auth
  href: https://artifacts.apis.io/sensorum-health/security/sensorum-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sensorum-health-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/sensorum-health/llms/sensorum-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sensorum-health-llms.txt
- group: commercial
  href: https://artifacts.apis.io/sensorum-health/terms/sensorum-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sensorum-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sensorum-health/privacy/sensorum-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sensorum-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sensorum-health/eligibility/sensorum-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sensorum-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sensorum-health/ai-preferences/sensorum-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sensorum-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sensorum-health/data-license/sensorum-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sensorum-health-data-license.yml
created: '2026-07-17'
description: Sensorum Health is a healthcare technology company that provides home-based, fully passive sensor technology and integrated clinical services to identify and triage the earliest signs of health decline in older adults living with chronic conditions. The platform monitors patients 24/7 in their own homes without requiring wearables, smartphones, or WiFi, then coordinates clinical interventions when concerning health patterns emerge — with the goal of preventing avoidable hospital admissions. Backed by GV (Google Ventures). Added to the API Evangelist network as a company/provider record; no public API, specification, or developer program has been published as of this profile.
image: https://cdn.prod.website-files.com/647de98889842cddfd7e0812/648286796590cb2cc59680af_1200x630-Open-Graph-Meta-Image-Sensorum.png
layout: provider
modified: '2026-07-21'
name: Sensorum Health
nav: Providers
network: true
overview: 'Sensorum Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Life Sciences, Health, Remote Patient Monitoring, and Digital Health.


  Sensorum Health''s developer surface includes support, engineering blog, and 11 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 12.1
      score: 9.6
      weight: 0.15
    base: 13.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.95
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
  previous_composite: 12.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sensorum-health/sensorum-health-2026-09-02T154916.png
security:
- kind: domain-security
  name: Sensorum Health Domain Security
  slug: sensorum-health-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: sensorum-health
tags:
- Company
- Life Sciences
- Health
- Remote Patient Monitoring
- Digital Health
- Elderly Care
- Sensors
- Chronic Care
website: https://www.sensorum.ai
---
