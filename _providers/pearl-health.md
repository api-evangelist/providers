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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://pearlhealth.com
- group: company
  title: ''
  type: Blog
  url: https://www.pearlhealth.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pearlhealth.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pearlhealth.com/terms-of-use
- group: auth
  href: https://artifacts.apis.io/pearl-health/security/pearl-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pearl-health-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/pearl-health/terms/pearl-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pearl-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pearl-health/privacy/pearl-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pearl-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pearl-health/eligibility/pearl-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pearl-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/pearl-health/ai-preferences/pearl-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/pearl-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/pearl-health/data-license/pearl-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pearl-health-data-license.yml
created: '2026-07-17'
description: Pearl Health is a healthcare technology company that provides value-based care intelligence for physicians, primary care practices, physician networks, and health systems. Its platform acts as an operating system for value-based care, ingesting Medicare claims data, ADT feeds, and EHR information to identify high-risk patients, prioritize care activities with actionable next steps and automated administrative workflows, and optimize financial performance under Traditional Medicare and Medicare Advantage risk arrangements. Pearl reports serving 5,000+ providers across 40+ states, managing roughly 250,000 beneficiaries. The company connects to existing EHR systems but does not publish a public developer API, SDK, or developer portal. This profile was surfaced as an a16z and SV Angel portfolio company and enriched from the provider's public web surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pearl-health.png
layout: provider
modified: '2026-07-20'
name: Pearl Health
nav: Providers
network: true
overview: 'Pearl Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Value-Based Care, Medicare, and Health Systems.


  Pearl Health''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 11.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.02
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pearl-health/pearl-health-2026-08-07T191734.png
security:
- kind: domain-security
  name: Pearl Health Domain Security
  slug: pearl-health-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pearl-health
tags:
- Company
- Healthcare
- Value-Based Care
- Medicare
- Health Systems
- Primary Care
- Population Health
- Health Analytics
website: https://pearlhealth.com
---
