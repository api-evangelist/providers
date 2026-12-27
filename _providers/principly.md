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
  href: https://artifacts.apis.io/principly/security/principly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/principly-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://backer.com
- group: commercial
  title: ''
  type: Pricing
  url: https://backer.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://backer.com/blog
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.backer.com/en/
- group: operate
  title: ''
  type: Support
  url: https://help.backer.com/en/
- group: start
  title: ''
  type: SignUp
  url: https://app.backer.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.backer.com/signin
created: '2026-07-17'
description: Principly, Inc. is an SEC-registered investment adviser that operates the consumer fintech product Backer (backer.com), a mobile-first platform for opening and managing 529 education savings plans. Backer lets parents open a 529 plan in minutes, automate contributions, and share custom gifting links so family and friends can contribute to a child's college fund. The service helps families choose among more than 100 U.S. 529 plans, reporting 250K+ users and $70M+ saved. It is a consumer-facing mobile and web application and does not publish a public developer API, documentation, or SDKs. Principly is backed by 500 Global and was added to the API Evangelist network as a portfolio company.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/principly.png
layout: provider
modified: '2026-07-20'
name: Principly
nav: Providers
network: true
overview: 'Principly is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Financial Services, 529 Plans, and Education Savings.


  Principly''s developer surface includes pricing, engineering blog, support, signup flow, and 4 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.43
      facet: regulatory
      mean: 18.4
      score: 2.2
      weight: 0.15
    base: 10.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.33
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 8.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/principly/principly-2026-09-02T152029.png
security:
- kind: domain-security
  name: Principly Domain Security
  slug: principly-domain-security
  summary_line: TLSv1.3 · DMARC
slug: principly
tags:
- Company
- Fintech
- Financial Services
- 529 Plans
- Education Savings
- College Savings
- Consumer Finance
- Investment Adviser
- Mobile App
website: https://backer.com
---
