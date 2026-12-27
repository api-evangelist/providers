---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
  href: https://artifacts.apis.io/divvydiary/plans/divvydiary-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/divvydiary-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/divvydiary/hosts/divvydiary-hosts.yml
  title: ''
  type: Hosts
  url: hosts/divvydiary-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://divvydiary.com/help
- group: company
  title: ''
  type: Newsroom
  url: https://divvydiary.com/press
- group: start
  title: ''
  type: Login
  url: https://divvydiary.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/divvydiary
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.divvydiary.com/de/
- group: auth
  href: https://artifacts.apis.io/divvydiary/security/divvydiary-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/divvydiary-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://divvydiary.com/
- group: docs
  title: ''
  type: Documentation
  url: https://divvydiary.com/en/
- group: commercial
  title: ''
  type: Pricing
  url: https://divvydiary.com/en/pricing
- group: company
  title: ''
  type: Blog
  url: https://divvydiary.com/en/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://divvydiary.com/en/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://divvydiary.com/en/privacy
- group: commercial
  href: https://artifacts.apis.io/divvydiary/terms/divvydiary-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/divvydiary-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/divvydiary/privacy/divvydiary-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/divvydiary-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/divvydiary/data-license/divvydiary-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/divvydiary-data-license.yml
coverage:
  checked: '2026-10-27'
  detail: All probed spec URLs on api, dev, and research hosts returned redirects or 404, and no OpenAPI/AsyncAPI/GraphQL files were found.
  evidence:
  - status: 404
    url: https://api.divvydiary.com/openapi.json
  - status: 302
    url: https://dev.divvydiary.com/openapi.json
  - status: 301
    url: https://research.divvydiary.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-27'
description: DivvyDiary provides a personal dividend calendar platform that helps investors track current and future dividend payments across global stocks and ETFs. Users can create portfolios, receive notifications, and visualize cash flow, while the service offers extensive data on dividend dates, amounts, and yields. The platform includes features such as calendar export, mobile alerts, and integration with financial tools, aiming to strengthen shareholder culture through transparent dividend tracking.
image: https://divvydiary.com/social.png
layout: provider
modified: '2026-10-27'
name: DivvyDiary
nav: Providers
network: true
overview: 'DivvyDiary is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Investment, Dividend, and Portfolio.


  DivvyDiary''s developer surface includes support, documentation, pricing, engineering blog, and 13 more developer resources.'
plans:
- name: DivvyDiary Plans Pricing
  plan_count: 2
  slug: divvydiary-plans-pricing
random_paper: 19
score:
  band: emerging
  composite: 22.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 23.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.68
  coverage:
    artifact_dirs: 13
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 50.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.7
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/divvydiary/divvydiary-2026-11-03T130816.png
security:
- kind: domain-security
  name: DivvyDiary Domain Security
  slug: divvydiary-domain-security
  summary_line: TLSv1.3 · DMARC
slug: divvydiary
tags:
- Company
- Finance
- Investment
- Dividend
- Portfolio
website: https://divvydiary.com/
---
