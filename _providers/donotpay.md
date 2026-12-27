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
  url: https://donotpay.com
- group: start
  title: ''
  type: SignUp
  url: https://donotpay.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://donotpay.com/learn/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://donotpay.com/learn/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://donotpay.com/learn/
- group: operate
  title: ''
  type: Support
  url: https://donotpay.com/contact/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.donotpay.com/
- group: auth
  href: https://artifacts.apis.io/donotpay/security/donotpay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/donotpay-domain-security.yml
- group: design
  href: https://artifacts.apis.io/donotpay/lifecycle/donotpay-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/donotpay-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/donotpay/terms/donotpay-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/donotpay-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/donotpay/privacy/donotpay-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/donotpay-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/donotpay/eligibility/donotpay-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/donotpay-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/donotpay/data-license/donotpay-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/donotpay-data-license.yml
created: '2026-07-17'
description: DoNotPay is an AI-powered consumer advocacy platform, founded in 2015 by Joshua Browder and marketed as the "robot lawyer." It offers a web-based consumer product with 100+ AI-assisted tools that help people cancel subscriptions and free trials, dispute parking tickets and traffic violations, file chargebacks and refunds, negotiate and lower bills, find unclaimed money, fight robocalls, generate virtual cards for safe trial signups, and automate customer-service interactions. DoNotPay is a direct consumer application and does not publish a public developer API, SDK, or developer portal; it is tracked here as an API Evangelist company profile.
image: https://donotpay-assets.s3-us-west-2.amazonaws.com/dnp-logo.png
layout: provider
modified: '2026-07-18'
name: DoNotPay
nav: Providers
network: true
overview: 'DoNotPay is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Legal Tech, Consumer Advocacy, and Artificial Intelligence.


  DoNotPay''s developer surface includes signup flow, engineering blog, support, and 10 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 15.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.46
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
    operational_transparency: 7.1
  previous_composite: 14.5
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
screenshot: https://apis.io/screenshots/donotpay/donotpay-2026-07-25T212255.png
security:
- kind: domain-security
  name: DoNotPay Domain Security
  slug: donotpay-domain-security
  summary_line: TLSv1.3 · DMARC
slug: donotpay
tags:
- Company
- Consumer
- Legal Tech
- Consumer Advocacy
- Artificial Intelligence
- Automation
- Consumer Protection
website: https://donotpay.com
---
