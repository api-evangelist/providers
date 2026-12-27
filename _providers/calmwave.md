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
- group: other
  href: https://artifacts.apis.io/calmwave/hosts/calmwave-hosts.yml
  title: ''
  type: Hosts
  url: hosts/calmwave-hosts.yml
- group: other
  href: https://artifacts.apis.io/calmwave/vendors/calmwave-vendors.yml
  title: ''
  type: Vendors
  url: vendors/calmwave-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.calmwave.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://calmwave.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://calmwave.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://calmwave.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/calmwave
- group: auth
  href: https://artifacts.apis.io/calmwave/security/calmwave-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/calmwave-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://calmwave.com
- group: commercial
  href: https://artifacts.apis.io/calmwave/terms/calmwave-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/calmwave-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/calmwave/privacy/calmwave-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/calmwave-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/calmwave/compliance/calmwave-compliance.yml
  title: ''
  type: Attestations
  url: compliance/calmwave-compliance.yml
- group: other
  href: https://artifacts.apis.io/calmwave/eligibility/calmwave-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/calmwave-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/calmwave/ai-preferences/calmwave-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/calmwave-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/calmwave/data-license/calmwave-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/calmwave-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://calmwave.ai
  reason: no-developer-program
  state: none
created: '2026-10-25'
description: CalmWave provides a data foundation for safer patient care by fusing alarms, vitals, and electronic health record data into real-time intelligence that scales across healthcare systems. Their platform enables hospitals and clinics to monitor patient status continuously, reduce alarm fatigue, and improve clinical outcomes through actionable insights and predictive analytics.
image: https://calmwave.com/wp-content/uploads/2025/09/home-video-thumb.jpg
layout: provider
modified: '2026-10-25'
name: CalmWave
nav: Providers
network: true
overview: 'CalmWave is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Data Platform, Patient Safety, and Real-Time Analytics.


  CalmWave''s developer surface includes engineering blog and 14 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.22
      facet: regulatory
      mean: 12.1
      score: 10.6
      weight: 0.15
    base: 14.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.2
  coverage:
    artifact_dirs: 16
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
    operational_transparency: 4.8
  previous_composite: 14.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/calmwave/calmwave-2026-11-03T123038.png
security:
- kind: domain-security
  name: CalmWave Domain Security
  slug: calmwave-domain-security
  summary_line: TLSv1.3
slug: calmwave
tags:
- Company
- Healthcare
- Data Platform
- Patient Safety
- Real-Time Analytics
website: https://calmwave.com
---
