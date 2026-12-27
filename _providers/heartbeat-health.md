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
  url: https://heartbeathealth.com/
- group: company
  title: ''
  type: Blog
  url: https://www.heartbeathealth.com/pulsepoints-blog/
- group: operate
  title: ''
  type: Support
  url: https://www.heartbeathealth.com/lets-talk/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.heartbeathealth.com/general-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.heartbeathealth.com/privacy/
- group: auth
  title: ''
  type: Compliance
  url: https://www.heartbeathealth.com/compliance/
- group: auth
  href: https://artifacts.apis.io/heartbeat-health/security/heartbeat-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/heartbeat-health-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/heartbeat-health/terms/heartbeat-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/heartbeat-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/heartbeat-health/privacy/heartbeat-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/heartbeat-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/heartbeat-health/eligibility/heartbeat-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/heartbeat-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/heartbeat-health/ai-preferences/heartbeat-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/heartbeat-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/heartbeat-health/data-license/heartbeat-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/heartbeat-health-data-license.yml
created: '2026-07-17'
description: Heartbeat Health is a New York-based modern cardiology practice delivering remote and virtual cardiovascular care. The company combines early detection, home-based cardiac diagnostics, remote patient monitoring, risk stratification and evidence-based care coordination to proactively identify, treat and manage moderate-to-high cardiovascular risk. It serves hospitals and health systems, payors and employer groups, providers and ACOs, and in-home care providers, reporting outcomes such as 90%+ of patients reaching target blood pressure and a 53% reduction in cardiac readmissions. Backed by Optum Ventures, DaVita Venture Group and Echo Health Ventures, it is a care-delivery organization rather than a public API provider; no developer portal, API documentation, or public API surface was found during enrichment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/heartbeat-health.png
layout: provider
modified: '2026-07-19'
name: Heartbeat Health
nav: Providers
network: true
overview: 'Heartbeat Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Wellness, Cardiology, Telehealth, and Remote Patient Monitoring.


  Heartbeat Health''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.09
      facet: regulatory
      mean: 12.1
      score: 11.5
      weight: 0.15
    base: 13.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.79
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/heartbeat-health/heartbeat-health-2026-07-25T220850.png
security:
- kind: domain-security
  name: Heartbeat Health Domain Security
  slug: heartbeat-health-domain-security
  summary_line: TLSv1.3 · DMARC
slug: heartbeat-health
tags:
- Company
- Health Wellness
- Cardiology
- Telehealth
- Remote Patient Monitoring
- Digital Health
- Cardiovascular Care
website: https://heartbeathealth.com/
---
