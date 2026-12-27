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
  url: https://www.rovi.health/blog/
- group: auth
  href: https://artifacts.apis.io/rovi-health/security/rovi-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rovi-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rovi.health
- group: start
  title: ''
  type: Login
  url: https://app.rovi.health
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rovi.health/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rovi.health/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/rovi-health/terms/rovi-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rovi-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rovi-health/privacy/rovi-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rovi-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rovi-health/eligibility/rovi-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rovi-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rovi-health/ai-preferences/rovi-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rovi-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/rovi-health/data-license/rovi-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rovi-health-data-license.yml
created: '2026-07-17'
description: Rovi Health is a clinical navigation platform for employer health plans that puts "a clinician in every member's pocket." Members get text-based access to registered nurse care advisors who help them find high-quality, in-network doctors and specialists, navigate their insurance benefits and coverage, and coordinate care across every stage of treatment. The company also uses AI agents to search millions of pricing and quality data points to surface the best in-network providers for complex care and to handle appointment scheduling, aiming to help employers cut 10-20% of healthcare spend while improving employee outcomes. Rovi Health was a Y Combinator (Fall 2025) company operating in the digital health, health insurance navigation, and consumer health services space. As of this enrichment pass Rovi Health publishes no public API, SDK, or developer documentation surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rovi-health.png
layout: provider
modified: '2026-10-06'
name: Rovi Health
nav: Providers
network: true
overview: 'Rovi Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Digital Health, and Health Insurance.


  Rovi Health''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 13.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.16
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.2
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
screenshot: https://apis.io/screenshots/rovi-health/rovi-health-2026-09-02T154142.png
security:
- kind: domain-security
  name: Rovi Health Domain Security
  slug: rovi-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rovi-health
tags:
- Company
- Health
- Healthcare
- Digital Health
- Health Insurance
- Care Navigation
- Employer Benefits
- Telehealth
website: https://www.rovi.health
---
