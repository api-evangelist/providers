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
  url: https://www.amerigroup.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.amerigroup.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.amerigroup.com/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://www.amerigroup.com/contact-us
- group: start
  title: ''
  type: ProviderPortal
  url: https://provider.amerigroup.com/
- group: auth
  href: https://artifacts.apis.io/amerigroup/security/amerigroup-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amerigroup-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/amerigroup/terms/amerigroup-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amerigroup-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amerigroup/privacy/amerigroup-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amerigroup-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amerigroup/eligibility/amerigroup-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amerigroup-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/amerigroup/data-license/amerigroup-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/amerigroup-data-license.yml
created: '2026-07-17'
description: Amerigroup is a US health insurance company specializing in publicly funded health care, offering Medicaid managed care coverage to low-income families, children, pregnant women, seniors, and people with disabilities. It operates today as Amerigroup Community Care in Georgia and is part of Elevance Health (formerly WellPoint/Anthem), which acquired the company in 2012 and has since rebranded most Amerigroup plans to Wellpoint. Amerigroup coordinates benefits, provider networks, and care management for state Medicaid and related government health programs. Members and health-care providers interact through the amerigroup.com member site and a separate provider portal; the company exposes no public developer API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amerigroup.png
layout: provider
modified: '2026-07-17'
name: Amerigroup
nav: Providers
network: true
overview: 'Amerigroup is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Insurance, Medicaid, Managed Care, and Healthcare.


  Amerigroup''s developer surface includes support and 9 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.4
      facet: regulatory
      mean: 16.6
      score: 7.3
      weight: 0.15
    base: 9.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.15
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 8.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/amerigroup/amerigroup-2026-07-25T200054.png
security:
- kind: domain-security
  name: Amerigroup Domain Security
  slug: amerigroup-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: amerigroup
tags:
- Company
- Health Insurance
- Medicaid
- Managed Care
- Healthcare
- Government Programs
- Georgia
- Elevance Health
website: https://www.amerigroup.com/
---
