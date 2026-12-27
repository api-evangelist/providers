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
  href: https://artifacts.apis.io/abbycare/security/abbycare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/abbycare-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.abbycare.org/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.abbycare.org/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.abbycare.org/privacy
- group: commercial
  href: https://artifacts.apis.io/abbycare/terms/abbycare-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/abbycare-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/abbycare/privacy/abbycare-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/abbycare-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/abbycare/eligibility/abbycare-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/abbycare-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/abbycare/ai-preferences/abbycare-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/abbycare-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/abbycare/data-license/abbycare-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/abbycare-data-license.yml
created: '2026-07-17'
description: Abby Care (Wellspring Care Inc.) is a family caregiving platform that helps families deliver professional care at home and get paid for it. It provides no-cost caregiver certification and CNA training, employment, payroll and Medicaid enrollment support, and an AI-assisted care-management platform (AbbyOS / AbbyAid) for real-time care documentation and insights. Backed by Khosla Ventures. The company operates a public marketing website but publishes no public developer API, developer portal, or API documentation; this profile captures the identity and domain-security posture that could be verified from public sources.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/abbycare.png
layout: provider
modified: '2026-07-17'
name: Abbycare
nav: Providers
network: true
overview: Abbycare is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Caregiving, Home Care, and Medicaid.
random_paper: 25
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.46
      facet: regulatory
      mean: 12.1
      score: 9.0
      weight: 0.15
    base: 11.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.74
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
    operational_transparency: 0.0
  previous_composite: 10.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/abbycare/abbycare-2026-07-25T181404.png
security:
- kind: domain-security
  name: Abbycare Domain Security
  slug: abbycare-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: abbycare
tags:
- Company
- Healthcare
- Caregiving
- Home Care
- Medicaid
- Health Tech
- Artificial Intelligence
website: https://www.abbycare.org/
---
