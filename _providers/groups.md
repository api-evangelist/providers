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
  href: https://artifacts.apis.io/groups/security/groups-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/groups-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.joingroups.com/
- group: company
  title: ''
  type: Blog
  url: https://www.joingroups.com/stories-and-resources/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.joingroups.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.joingroups.com/terms-of-use/
- group: commercial
  href: https://artifacts.apis.io/groups/terms/groups-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/groups-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/groups/privacy/groups-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/groups-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/groups/eligibility/groups-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/groups-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/groups/ai-preferences/groups-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/groups-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/groups/data-license/groups-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/groups-data-license.yml
created: '2026-07-17'
description: Groups (Groups Recover Together, joingroups.com) is a healthcare provider delivering outpatient opioid use disorder treatment that combines Suboxone (buprenorphine) medication-assisted treatment with weekly group therapy and individual care coordination. Founded in 2014 and backed by Bessemer Venture Partners, Groups operates in-person locations nationwide alongside a virtual/telehealth care option and a member mobile app, accepting most commercial insurance and Medicaid. It is CARF-accredited and focuses on accessible, non-judgmental, long-term recovery. This is a company profile in the API Evangelist network; Groups is a direct-to-consumer clinical service and publishes no public developer API surface at the time of profiling.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/groups.png
layout: provider
modified: '2026-07-19'
name: Groups
nav: Providers
network: true
overview: 'Groups is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Addiction Treatment, Opioid Use Disorder, and Medication-Assisted Treatment.


  Groups'' developer surface includes engineering blog and 9 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 12.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.87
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
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 11.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/groups/groups-2026-07-25T220355.png
security:
- kind: domain-security
  name: Groups Domain Security
  slug: groups-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: groups
tags:
- Company
- Healthcare
- Addiction Treatment
- Opioid Use Disorder
- Medication-Assisted Treatment
- Telehealth
- Behavioral Health
- Recovery
website: https://www.joingroups.com/
---
