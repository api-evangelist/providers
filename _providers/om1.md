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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 1.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/om1/security/om1-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/om1-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://om1.com
- group: company
  title: ''
  type: Blog
  url: https://om1.com/resources/blogs/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://om1.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://om1.com/terms-and-conditions/
- group: operate
  title: ''
  type: Support
  url: https://om1.com/contact-us/
- group: start
  title: ''
  type: SignUp
  url: https://om1.com/request-a-demo/
- group: commercial
  href: https://artifacts.apis.io/om1/terms/om1-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/om1-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/om1/privacy/om1-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/om1-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/om1/eligibility/om1-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/om1-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/om1/ai-preferences/om1-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/om1-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/om1/data-license/om1-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/om1-data-license.yml
created: '2026-07-17'
description: OM1 is an AI-powered healthcare analytics and real-world data company that generates real-world evidence from clinical, EMR, and claims data. Its PhenOM foundation model is trained on billions of patient-years to identify patient phenotypes, accelerate diagnosis, and predict future medical events, risks, and responses to treatment. OM1 delivers clinical registries, automated observational studies, patient-finding and outcomes-prediction solutions, and curated real-world datasets covering hundreds of millions of patients to life sciences, biopharma, payer, and provider organizations. OM1 does not currently publish a public developer API, developer portal, or machine-readable API documentation surface.
image: https://om1.com/favicon.ico
layout: provider
modified: '2026-07-20'
name: Om1
nav: Providers
network: true
overview: 'Om1 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Real-World Data, Real-World Evidence, and Artificial Intelligence.


  Om1''s developer surface includes engineering blog, support, signup flow, and 9 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 12.1
      score: 8.2
      weight: 0.15
    base: 15.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.88
  coverage:
    artifact_dirs: 11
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
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 14.9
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
screenshot: https://apis.io/screenshots/om1/om1-2026-08-07T190129.png
security:
- kind: domain-security
  name: Om1 Domain Security
  slug: om1-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: om1
tags:
- Company
- Healthcare
- Real-World Data
- Real-World Evidence
- Artificial Intelligence
- Machine Learning
- Analytics
- Life Sciences
- Clinical Data
- Data
website: https://om1.com
---
