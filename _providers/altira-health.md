---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
- group: commercial
  title: ''
  type: Pricing
  url: https://www.altirahealth.com/medicare-special-needs-plan
- group: commercial
  href: https://artifacts.apis.io/altira-health/plans/altira-health-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/altira-health-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/altira-health/security/altira-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/altira-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.altirahealth.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.altirahealth.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.altirahealth.com/terms-conditions
- group: operate
  title: ''
  type: Support
  url: https://www.altirahealth.com/contact-us
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/altira-health
- group: commercial
  href: https://artifacts.apis.io/altira-health/terms/altira-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/altira-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/altira-health/privacy/altira-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/altira-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/altira-health/eligibility/altira-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/altira-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/altira-health/ai-preferences/altira-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/altira-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/altira-health/data-license/altira-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/altira-health-data-license.yml
created: '2026-07-17'
description: Altira Health is a San Francisco-based healthcare technology company, founded in 2025, building AI-powered clinical follow-up for health systems. Its virtual clinical assistant, Lena, engages discharged and at-risk patients over voice and SMS, carries clinical context from the EMR across interactions, adapts across languages, escalates to human clinicians when needed, and documents findings directly back into the electronic medical record. The platform aims to recover clinician staff time and reduce hospital readmissions, and advertises API, webhook, dashboard, and analytics surfaces for connected EMR workflows (no public developer portal or API documentation is published as of this profile). Backed by Homebrew, Coalition, Focal, Stone Mountain Ventures, and Wireframe Ventures.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/altira-health.png
layout: provider
modified: '2026-07-17'
name: Altira Health
nav: Providers
network: true
overview: 'Altira Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Health Tech, Clinical, and Artificial Intelligence.


  Altira Health''s developer surface includes pricing, support, and 11 more developer resources.'
plans:
- name: Altira Health Plans Pricing
  plan_count: 0
  slug: altira-health-plans-pricing
random_paper: 32
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 12.1
      score: 8.2
      weight: 0.15
    base: 14.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.98
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 14.0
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
screenshot: https://apis.io/screenshots/altira-health/altira-health-2026-07-25T195835.png
security:
- kind: domain-security
  name: Altira Health Domain Security
  slug: altira-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: altira-health
tags:
- Company
- Healthcare
- Health Tech
- Clinical
- Artificial Intelligence
- Patient Engagement
- Electronic Health Records
- Voice
- SMS
website: https://www.altirahealth.com
---
