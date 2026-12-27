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
  type: Blog
  url: https://www.miluhealth.com/blog
- group: auth
  href: https://artifacts.apis.io/milu-health/security/milu-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/milu-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.miluhealth.com/
- group: company
  title: ''
  type: About
  url: https://www.miluhealth.com/about
- group: operate
  title: ''
  type: Support
  url: https://www.miluhealth.com/contact
- group: start
  title: ''
  type: SignUp
  url: https://app.miluhealth.com/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.miluhealth.com/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.miluhealth.com/legal/terms-and-conditions
- group: commercial
  href: https://artifacts.apis.io/milu-health/terms/milu-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/milu-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/milu-health/privacy/milu-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/milu-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/milu-health/eligibility/milu-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/milu-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/milu-health/ai-preferences/milu-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/milu-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/milu-health/data-license/milu-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/milu-health-data-license.yml
created: '2026-07-17'
description: Milu Health is a health technology company that pairs a virtual care team with an AI engine to help employees and their families get higher-quality healthcare at a lower cost. Founded in 2023 by Sasha Gribov and Gautam Kumar, Milu integrates directly with electronic health record (EHR) data from tens of thousands of provider groups and health systems to proactively flag medication issues, care gaps, fairly priced and high-quality doctors, incorrect medical bills, and more affordable medications. The platform also ingests an employer's health plan and benefits so it can notify members when an existing benefit could help. Milu is offered through employers and benefits advisors as well as directly to individuals. The company raised a $4.8M seed round led by a16z Bio + Health in March 2024. This profile was added to the API Evangelist network as an a16z portfolio company; Milu does not currently publish a public developer API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/milu-health.png
layout: provider
modified: '2026-10-06'
name: Milu Health
nav: Providers
network: true
overview: 'Milu Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Digital Health, and Health Savings.


  Milu Health''s developer surface includes engineering blog, support, signup flow, and 10 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 12.1
      score: 8.2
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.02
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 12.0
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
screenshot: https://apis.io/screenshots/milu-health/milu-health-2026-08-07T172920.png
security:
- kind: domain-security
  name: Milu Health Domain Security
  slug: milu-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: milu-health
tags:
- Company
- Health
- Healthcare
- Digital Health
- Health Savings
- Artificial Intelligence
- Employee Benefits
- Electronic Health Records
website: https://www.miluhealth.com/
---
