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
  href: https://artifacts.apis.io/brightside/security/brightside-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brightside-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gobrightside.com
- group: company
  title: ''
  type: Blog
  url: https://gobrightside.com/blog
- group: company
  title: ''
  type: About
  url: https://gobrightside.com/about
- group: company
  title: ''
  type: Careers
  url: https://gobrightside.com/careers
- group: operate
  title: ''
  type: Support
  url: https://gobrightside.com/contact-us
- group: start
  title: ''
  type: SignUp
  url: https://gobrightside.com/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gobrightside.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gobrightside.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/brightside/terms/brightside-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/brightside-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/brightside/privacy/brightside-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/brightside-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/brightside/eligibility/brightside-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/brightside-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/brightside/ai-preferences/brightside-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/brightside-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/brightside/data-license/brightside-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/brightside-data-license.yml
created: '2026-07-17'
description: Brightside (Brightside Benefit, Inc.) is an employer-sponsored financial care benefit that helps working families reduce everyday money stress. Delivered as an employee benefit through employers, Brightside pairs each employee with a human Financial Assistant and a mobile/web app offering emergency cash and loans, debt management and credit-score improvement, savings and early wage access, bill negotiation, crisis support (eviction, utilities, food), and guidance through major life events. The company is backed by a16z, Obvious Ventures, and Trinity Ventures. Brightside is a consumer-facing benefits platform and does not currently publish a public developer API or documentation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/brightside.png
layout: provider
modified: '2026-07-18'
name: Brightside
nav: Providers
network: true
overview: 'Brightside is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Wellness, Employee Benefits, Financial Services, and Personal Finance.


  Brightside''s developer surface includes engineering blog, support, signup flow, and 11 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 14.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.92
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
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/brightside/brightside-2026-07-25T203852.png
security:
- kind: domain-security
  name: Brightside Domain Security
  slug: brightside-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: brightside
tags:
- Company
- Financial Wellness
- Employee Benefits
- Financial Services
- Personal Finance
- Fintech
- Financial Care
website: https://gobrightside.com
---
