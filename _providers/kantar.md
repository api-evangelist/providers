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
api_count: 1
apis:
- description: Discover APIs, learn how to use them, try them out interactively, and sign up to acquire keys.
  name: Kantar API
  slug: kantar-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/kantar/hosts/kantar-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kantar-hosts.yml
- group: other
  href: https://artifacts.apis.io/kantar/vendors/kantar-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kantar-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.kantar.com/investor-relations/register
- group: company
  title: ''
  type: Newsroom
  url: https://www.kantar.com/industries/media
- group: auth
  href: https://artifacts.apis.io/kantar/security/kantar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kantar-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kantar.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.kantar.com/campaigns/api
- group: docs
  title: ''
  type: Documentation
  url: https://www.kantar.com/campaigns/api
- group: docs
  title: ''
  type: APIReference
  url: https://www.kantar.com/campaigns/api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.kantar.com/campaigns/api
- group: operate
  title: ''
  type: Support
  url: https://www.kantar.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kantar.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kantar.com/cookies-policies
- group: commercial
  href: https://artifacts.apis.io/kantar/terms/kantar-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kantar-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kantar/privacy/kantar-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kantar-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kantar/eligibility/kantar-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kantar-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/kantar/data-license/kantar-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kantar-data-license.yml
coverage:
  checked: '2026-10-28'
  detail: Developer portal requires sign‑in to view APIs, blocking unauthenticated access.
  evidence:
  - status: 302
    url: https://portal.api.kantar.com/apis
  reason: partner-login
  state: gated
created: '2026-10-28'
description: Kantar is a global data, insights, and consulting firm that helps brands understand consumer behavior, market trends, and brand performance. Through extensive research, advanced analytics, and strategic advisory services, Kantar delivers actionable intelligence to drive business decisions across advertising, media, retail, and product development. The company operates in over 100 markets, offering a wide range of solutions including brand health tracking, audience measurement, and digital transformation consulting.
image: https://www.kantar.com/-/media/project/kantar/global/may-cx-header.png
layout: provider
modified: '2026-10-28'
name: Kantar
nav: Providers
network: true
overview: 'Kantar is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Data, Insights, Market Research, Analytics, and Consulting.


  Kantar''s developer surface includes signup flow, documentation, API reference, getting-started guide, support, and 12 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 21.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 22.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.53
  coverage:
    artifact_dirs: 13
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.5
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/kantar/kantar-2026-11-03T134311.png
security:
- kind: domain-security
  name: Kantar Domain Security
  slug: kantar-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kantar
tags:
- Data
- Insights
- Market Research
- Analytics
- Consulting
website: https://kantar.com/
---
