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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://peopleonehealth.com
- group: company
  title: ''
  type: Blog
  url: https://peopleonehealth.com/blog/advanced-primary-care-employers/
- group: operate
  title: ''
  type: Support
  url: https://peopleonehealth.com/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://peopleonehealth.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://peopleonehealth.com/terms-of-use/
- group: start
  title: ''
  type: Login
  url: https://portal.peopleonehealth.com/Account/Login
- group: auth
  href: https://artifacts.apis.io/peopleone-health/security/peopleone-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/peopleone-health-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/peopleone-health/terms/peopleone-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/peopleone-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/peopleone-health/privacy/peopleone-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/peopleone-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/peopleone-health/eligibility/peopleone-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/peopleone-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/peopleone-health/ai-preferences/peopleone-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/peopleone-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/peopleone-health/data-license/peopleone-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/peopleone-health-data-license.yml
created: '2026-07-17'
description: 'PeopleOne Health is a nationwide provider of value-based, employer-funded advanced primary care, delivering comprehensive physical and mental health services with no copays, deductibles, or coinsurance for members. Its model pairs dedicated care teams with a prevention-first approach to lower total cost of care for self-funded employers while improving member health outcomes, and it was named a 2024 Best Nationwide Primary Care Provider by the Validation Institute. Surfaced as a portfolio company of GV, PeopleOne Health operates as a healthcare services provider rather than an API platform: member access is delivered through a healow-based patient portal and a member portal, and no public developer API, OpenAPI specification, or developer documentation is published.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/peopleone-health.png
layout: provider
modified: '2026-07-20'
name: PeopleOne Health
nav: Providers
network: true
overview: 'PeopleOne Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Life Sciences, Healthcare, Primary Care, and Value-Based Care.


  PeopleOne Health''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 14.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.23
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 14.2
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
screenshot: https://apis.io/screenshots/peopleone-health/peopleone-health-2026-09-02T151014.png
security:
- kind: domain-security
  name: PeopleOne Health Domain Security
  slug: peopleone-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: peopleone-health
tags:
- Company
- Life Sciences
- Healthcare
- Primary Care
- Value-Based Care
- Employer Benefits
- Digital Health
website: https://peopleonehealth.com
---
