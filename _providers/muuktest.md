---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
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
  href: https://artifacts.apis.io/muuktest/plans/muuktest-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/muuktest-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://muuktest.com/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://muuktest.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://muuktest.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://muuktest.com/blog
- group: operate
  title: ''
  type: Support
  url: https://muuktest.com/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://muuktest.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://muuktest.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/muuktest/security/muuktest-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/muuktest-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/muuktest/terms/muuktest-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/muuktest-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/muuktest/privacy/muuktest-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/muuktest-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/muuktest/eligibility/muuktest-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/muuktest-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/muuktest/ai-preferences/muuktest-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/muuktest-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/muuktest/data-license/muuktest-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/muuktest-data-license.yml
created: '2026-07-17'
description: MuukTest (MuukLabs) is an AI-powered test automation and managed QA services company founded in 2019 that helps software teams reach high end-to-end test coverage in weeks rather than months. It blends an AI-driven automation platform with expert QA engineers to deliver end-to-end, functional, regression, API, and performance testing across web, mobile, and API surfaces, using self-healing scripts (Playwright, Selenium, Appium), CI/CD integration, and detailed bug reporting with repro steps, logs, recordings, and Slack alerts. MuukTest is a managed testing service delivered through a Chrome recorder and a dedicated team rather than a self-service public developer API; it is backed by Techstars, the NSF SBIR program, MassChallenge, and Google for Startups.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/muuktest.png
layout: provider
modified: '2026-10-06'
name: Muuktest
nav: Providers
network: true
overview: 'Muuktest is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Testing, Test Automation, QA, and Quality Assurance.


  Muuktest''s developer surface includes pricing, engineering blog, support, and 11 more developer resources.'
plans:
- name: Muuktest Plans Pricing
  plan_count: 2
  slug: muuktest-plans-pricing
random_paper: 18
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 17.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.94
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 16.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/muuktest/muuktest-2026-08-07T184456.png
security:
- kind: domain-security
  name: Muuktest Domain Security
  slug: muuktest-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: muuktest
tags:
- Company
- Testing
- Test Automation
- QA
- Quality Assurance
- API Testing
- Artificial Intelligence
- Developer Tools
- CI/CD
website: https://muuktest.com/
---
