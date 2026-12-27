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
  href: https://artifacts.apis.io/pivotal-health/security/pivotal-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pivotal-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pivotalhealth.ai/
- group: company
  title: ''
  type: About
  url: https://pivotalhealth.ai/about-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pivotalhealth.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pivotalhealth.ai/terms-and-conditions
- group: start
  title: ''
  type: SignUp
  url: https://pivotalhealth.ai/demo
- group: start
  title: ''
  type: Login
  url: https://app.radixhealth.io/
- group: other
  title: ''
  type: Resources
  url: https://pivotalhealth.ai/resources
- group: company
  title: ''
  type: Careers
  url: https://pivotalhealth.ai/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/radix-health-io/
- group: commercial
  href: https://artifacts.apis.io/pivotal-health/terms/pivotal-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pivotal-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pivotal-health/privacy/pivotal-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pivotal-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pivotal-health/eligibility/pivotal-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pivotal-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/pivotal-health/ai-preferences/pivotal-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/pivotal-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/pivotal-health/data-license/pivotal-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pivotal-health-data-license.yml
created: '2026-07-17'
description: Pivotal Health (formerly Radix Health) is a healthcare technology company and self-described "IDR Authority" that helps medical providers secure fair out-of-network reimbursement through the federal Independent Dispute Resolution (IDR) process created by the No Surprises Act. Its platform combines automated eligibility screening, dispute submission software integrated with major revenue cycle management (RCM) systems, payer data, and white-glove managed services across emergency medicine, anesthesiology, radiology, surgery, pathology, air ambulance, and hospitals and health systems. Pivotal Health is backed by Bessemer Venture Partners.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pivotal-health.png
layout: provider
modified: '2026-07-20'
name: Pivotal Health
nav: Providers
network: true
overview: 'Pivotal Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Revenue Cycle Management, Independent Dispute Resolution, and No Surprises Act.


  Pivotal Health''s developer surface includes signup flow and 14 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 13.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.83
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 12.8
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
screenshot: https://apis.io/screenshots/pivotal-health/pivotal-health-2026-09-02T151331.png
security:
- kind: domain-security
  name: Pivotal Health Domain Security
  slug: pivotal-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pivotal-health
tags:
- Company
- Healthcare
- Revenue Cycle Management
- Independent Dispute Resolution
- No Surprises Act
- Reimbursement
- Insurance Claims
- Health Tech
website: https://pivotalhealth.ai/
---
