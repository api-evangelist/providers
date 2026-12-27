---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/power/security/power-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/power-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/power/security/power-trust-center.yml
  title: ''
  type: Compliance
  url: security/power-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/power/security/power-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/power-domain-security.yml
- group: auth
  title: ''
  type: Security
  url: https://www.withpower.com/security
- group: company
  title: ''
  type: Website
  url: https://www.withpower.com/
- group: company
  title: ''
  type: About
  url: https://www.withpower.com/about-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.withpower.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.withpower.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/power/terms/power-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/power-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/power/privacy/power-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/power-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/power/compliance/power-compliance.yml
  title: ''
  type: Attestations
  url: compliance/power-compliance.yml
- group: other
  href: https://artifacts.apis.io/power/eligibility/power-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/power-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/power/ai-preferences/power-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/power-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/power/data-license/power-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/power-data-license.yml
created: '2026-07-17'
description: Power (withpower.com) is a clinical-trial search and matching platform that helps patients find and enroll in research studies. It maintains a database of tens of thousands of active clinical trials searchable by condition, location, and drug type, and connects patients, providers, research coordinators, and trial sponsors. Added to the API Evangelist network as a portfolio company of Anthemis and CRV; no public API surface was found during enrichment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/power.png
layout: provider
modified: '2026-07-20'
name: Power
nav: Providers
network: true
overview: Power is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Clinical Trials, Healthcare, Clinical Research, and Patient Matching.
random_paper: 37
score:
  band: emerging
  composite: 16.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.86
      facet: regulatory
      mean: 12.1
      score: 17.8
      weight: 0.15
    base: 15.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.69
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 16.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 17.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/power/power-2026-09-02T151837.png
security:
- kind: domain-security
  name: Power Domain Security
  slug: power-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Power Trust Center
  slug: power-trust-center
  summary_line: SOC 2, HIPAA
slug: power
tags:
- Company
- Clinical Trials
- Healthcare
- Clinical Research
- Patient Matching
- Health
website: https://www.withpower.com/
---
