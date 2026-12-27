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
  href: https://artifacts.apis.io/ansible-health/security/ansible-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ansible-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.ansiblehealth.com/
- group: company
  title: ''
  type: Blog
  url: https://www.ansiblehealth.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.ansiblehealth.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ansiblehealth.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ansiblehealth.com/terms-of-service
- group: commercial
  href: https://artifacts.apis.io/ansible-health/terms/ansible-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ansible-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ansible-health/privacy/ansible-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ansible-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ansible-health/eligibility/ansible-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ansible-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ansible-health/ai-preferences/ansible-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ansible-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ansible-health/data-license/ansible-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ansible-health-data-license.yml
created: '2026-07-17'
description: AnsibleHealth is a virtual-first, doctor-led telemedicine practice specializing in the management of COPD, congestive heart failure, and other chronic pulmonary and cardiac conditions from home. Serving patients across 50+ states, it combines virtual diagnosis and personalized treatment plans, remote patient monitoring of vitals like heart rate and blood oxygen, virtual physical therapy, smoking-cessation coaching, and medication and durable-medical-equipment ordering to reduce hospitalizations and emergency-room use. The practice accepts Medicare, Medicaid, and most major commercial insurance plans. It was surfaced as a portfolio company of Bessemer Venture Partners and added to the API Evangelist network; it publishes a patient-facing website but no public developer API surface at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ansible-health.png
layout: provider
modified: '2026-07-17'
name: Ansible Health
nav: Providers
network: true
overview: 'Ansible Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Telehealth, Virtual Care, and COPD.


  Ansible Health''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.09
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 12.1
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
screenshot: https://apis.io/screenshots/ansible-health/ansible-health-2026-07-25T200309.png
security:
- kind: domain-security
  name: Ansible Health Domain Security
  slug: ansible-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ansible-health
tags:
- Company
- Healthcare
- Telehealth
- Virtual Care
- COPD
- Chronic Care
- Remote Patient Monitoring
- Pulmonary
website: http://www.ansiblehealth.com/
---
