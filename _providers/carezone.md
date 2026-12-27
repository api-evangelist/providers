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
  href: https://artifacts.apis.io/carezone/security/carezone-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carezone-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://carezone.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://carezone.com/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://carezone.com/tos.html
- group: commercial
  href: https://artifacts.apis.io/carezone/terms/carezone-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/carezone-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/carezone/privacy/carezone-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/carezone-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/carezone/eligibility/carezone-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/carezone-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/carezone/ai-preferences/carezone-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/carezone-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/carezone/data-license/carezone-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/carezone-data-license.yml
created: '2026-07-17'
description: CareZone is a consumer digital-health company (Care Zone Inc., backed by Obvious Ventures) offering a medication-management and family health-organization platform. Its mobile app lets people scan pill bottles to track medications, set reminders, log health readings such as blood glucose and blood pressure, and organize care information for themselves and loved ones, with a free medication delivery service and Medicare savings consultations. CareFlow, CareZone's pharmacy platform, automates traditional pharmacy workflows behind an ecommerce experience. The app reports over 5 million installs. CareZone operates as a consumer product and does not publish a public developer program, API documentation, or SDKs; this profile captures its public identity and domain-security posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/carezone.png
layout: provider
modified: '2026-07-18'
name: Carezone
nav: Providers
network: true
overview: Carezone is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Human Health, Medication Management, Digital Health, and Pharmacy.
random_paper: 15
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 11.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.42
  coverage:
    artifact_dirs: 8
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
  previous_composite: 10.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/carezone/carezone-2026-07-25T204602.png
security:
- kind: domain-security
  name: Carezone Domain Security
  slug: carezone-domain-security
  summary_line: TLSv1.3 · DMARC
slug: carezone
tags:
- Company
- Human Health
- Medication Management
- Digital Health
- Pharmacy
- Consumer Health
- Care Coordination
website: https://carezone.com
---
