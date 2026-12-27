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
  url: https://www.theladders.com
- group: company
  title: Ladders News / Career Advice
  type: Blog
  url: https://www.theladders.com/career-advice
- group: commercial
  title: ''
  type: Pricing
  url: https://www.theladders.com/upgrade
- group: operate
  title: Ladders Help Center
  type: Support
  url: https://support.theladders.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.theladders.com/corporate/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.theladders.com/theladders-privacy
- group: auth
  href: https://artifacts.apis.io/the-ladders/security/the-ladders-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the-ladders-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/the-ladders/terms/the-ladders-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/the-ladders-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/the-ladders/privacy/the-ladders-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/the-ladders-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/the-ladders/eligibility/the-ladders-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/the-ladders-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/the-ladders/ai-preferences/the-ladders-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/the-ladders-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/the-ladders/data-license/the-ladders-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/the-ladders-data-license.yml
created: '2026-07-17'
description: Ladders (TheLadders.com) is a New York City based online job-search service founded in 2003 by Marc Cenedella that specializes in vetted executive and professional roles paying $100,000 or more per year. The subscription platform pairs a curated $100K+ job board with recruiter access, resume review and rewrite tools, AI-powered resume and LinkedIn optimization, and a daily career-news and advice product (Ladders News). It runs a consumer-facing web application with free Basic and paid Premium memberships and, as of this profile, publishes no public developer API, OpenAPI, or partner integration program.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/the-ladders.png
layout: provider
modified: '2026-07-21'
name: The Ladders
nav: Providers
network: true
overview: 'The Ladders is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Job, Careers, and Recruiting.


  The Ladders'' developer surface includes engineering blog, pricing, support, and 9 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.22
      facet: regulatory
      mean: 18.8
      score: 10.7
      weight: 0.15
    base: 14.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.09
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.1
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/the-ladders/the-ladders-2026-09-02T163351.png
security:
- kind: domain-security
  name: The Ladders Domain Security
  slug: the-ladders-domain-security
  summary_line: TLSv1.3 · DMARC
slug: the-ladders
tags:
- Company
- Consumer
- Job
- Careers
- Recruiting
- Job Search
- Executive Jobs
- Employment
- Human Resources
website: https://www.theladders.com
---
