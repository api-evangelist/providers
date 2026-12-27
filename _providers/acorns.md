---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Acorns Partner API combines OAuth and Partner APIs to allow authorized third parties (partners and aggregators) to access Acorns user data on behalf of said users. Organizations must complete an o
  name: Acorns Partner API
  slug: partner-api
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/acorns/security/acorns-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/acorns-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/acorns/security/acorns-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/acorns-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.acorns.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.acorns.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.acorns.com/pricing/
- group: auth
  title: ''
  type: Security
  url: https://www.acorns.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.acorns.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.acorns.com/terms
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.acorns.com/
- group: company
  title: ''
  type: Press
  url: https://www.acorns.com/press/
- group: company
  title: ''
  type: Blog
  url: https://www.acorns.com/learn/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/Acornsgrow
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/acorns/refs/heads/main/plans/plans.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/acorns/refs/heads/main/rate-limits/rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/acorns/refs/heads/main/finops/finops.yml
- group: commercial
  href: https://artifacts.apis.io/acorns/terms/acorns-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/acorns-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/acorns/privacy/acorns-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/acorns-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/acorns/eligibility/acorns-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/acorns-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/acorns/ai-preferences/acorns-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/acorns-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/acorns/data-license/acorns-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/acorns-data-license.yml
created: '2026-06-13'
description: Acorns is a micro-investing and personal finance platform that helps everyday Americans grow their wealth through automated round-up investments, diversified portfolios, retirement accounts, high-yield savings, and financial wellness tools. The Acorns Partner API enables authorized third parties to access Acorns user data on behalf of users via OAuth 2.0.
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/acorns.png
layout: provider
modified: '2026-06-13'
name: Acorns
nav: Providers
network: true
overview: 'Acorns is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Micro-Investing, Personal Finance, Fintech, Round-Ups, and Robo-Investing.


  Acorns'' developer surface includes pricing, engineering blog, GitHub presence, and 17 more developer resources.'
plans:
- name: Plans
  plan_count: 3
  slug: plans
random_paper: 6
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 20.4
      score: 16.8
      weight: 0.15
    base: 19.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.87
  coverage:
    artifact_dirs: 15
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 67.9
    operational_transparency: 14.3
  previous_composite: 18.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 16.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/acorns/acorns-2026-06-20T163923.png
security:
- kind: domain-security
  name: Acorns Domain Security
  slug: acorns-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Acorns Vulnerability Disclosure
  slug: acorns-vulnerability-disclosure
  summary_line: Bugcrowd
slug: acorns
tags:
- Micro-Investing
- Personal Finance
- Fintech
- Round-Ups
- Robo-Investing
- Retirement
- Savings
- Banking
- Financial Wellness
- Consumer Finance
website: https://www.acorns.com/
---
