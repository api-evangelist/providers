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
  href: https://artifacts.apis.io/equitybee/security/equitybee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/equitybee-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://equitybee.com/
- group: company
  title: ''
  type: Blog
  url: https://equitybee.com/blog
- group: operate
  title: ''
  type: Support
  url: https://equitybee.com/contact-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://equitybee.com/faq
- group: start
  title: ''
  type: SignUp
  url: https://equitybee.com/employees/signup
- group: start
  title: ''
  type: Login
  url: https://equitybee.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://equitybee.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://equitybee.com/privacy
- group: commercial
  href: https://artifacts.apis.io/equitybee/terms/equitybee-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/equitybee-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/equitybee/privacy/equitybee-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/equitybee-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/equitybee/eligibility/equitybee-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/equitybee-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/equitybee/data-license/equitybee-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/equitybee-data-license.yml
created: '2026-07-17'
description: EquityBee is a fintech marketplace that helps startup employees fund the exercise of their stock options before those options expire, giving them the cash needed to purchase their equity while the company is still private. On the other side of the marketplace, EquityBee connects accredited investors with the opportunity to invest in pre-IPO companies by funding those employee option exercises in exchange for a share of the future proceeds. Founded in 2018, the company operates a two-sided platform spanning startup employees, accredited investors, and the private companies whose equity underlies each funded position. EquityBee publishes a public marketing and account website but exposes no public developer API, SDK, or machine-readable API discovery surface at this time.
image: https://equitybee.com/ogimage5.png
layout: provider
modified: '2026-07-19'
name: EquityBee
nav: Providers
network: true
overview: 'EquityBee is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Financial Services, Equity, and Stock Options.


  EquityBee''s developer surface includes engineering blog, support, signup flow, and 10 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.52
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/equitybee/equitybee-2026-07-25T213552.png
security:
- kind: domain-security
  name: EquityBee Domain Security
  slug: equitybee-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: equitybee
tags:
- Company
- Fintech
- Financial Services
- Equity
- Stock Options
- Marketplace
- Investing
- Startups
- Pre-IPO
website: https://equitybee.com/
---
