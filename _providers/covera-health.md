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
  href: https://artifacts.apis.io/covera-health/security/covera-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/covera-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.coverahealth.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.coverahealth.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.coverahealth.com/termsconditions/
- group: company
  title: ''
  type: Blog
  url: https://www.coverahealth.com/news/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/covera-health/
- group: commercial
  href: https://artifacts.apis.io/covera-health/terms/covera-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/covera-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/covera-health/privacy/covera-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/covera-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/covera-health/eligibility/covera-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/covera-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/covera-health/ai-preferences/covera-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/covera-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/covera-health/data-license/covera-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/covera-health-data-license.yml
created: '2026-07-17'
description: Covera Health is a clinical intelligence company that delivers AI-powered quality insights across the healthcare ecosystem, beginning with diagnostic radiology. Its Connected Platform helps providers, health plans, and employers improve diagnostic accuracy and care coordination across high-cost conditions including musculoskeletal disorders, cancer, neurological disease, heart disease, chronic pain, and metabolic disease. Certified as a Patient Safety Organization by AHRQ, Covera focuses on reducing misdiagnosis, unnecessary cost, and patient harm from the point of diagnosis through care delivery, prior authorization, and claims administration. Backed by Insight Partners.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/covera-health.png
layout: provider
modified: '2026-07-18'
name: Covera Health
nav: Providers
network: true
overview: 'Covera Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Radiology, Artificial Intelligence, and Clinical Intelligence.


  Covera Health''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 12.1
      score: 8.2
      weight: 0.15
    base: 11.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.08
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/covera-health/covera-health-2026-07-25T210549.png
security:
- kind: domain-security
  name: Covera Health Domain Security
  slug: covera-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: covera-health
tags:
- Company
- Healthcare
- Radiology
- Artificial Intelligence
- Clinical Intelligence
- Diagnostics
- Health Plans
- Quality Insights
website: https://www.coverahealth.com/
---
