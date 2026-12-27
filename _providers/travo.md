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
- group: other
  href: https://artifacts.apis.io/travo/hosts/travo-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/travo-hosts.yml
- group: other
  href: https://artifacts.apis.io/travo/vendors/travo-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/travo-vendors.yml
- group: auth
  href: https://artifacts.apis.io/travo/security/travo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/travo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.travoai.com/
- group: start
  title: ''
  type: Login
  url: https://www.travoai.com/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.travoai.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.travoai.com/terms
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/travoai1
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.travoai.com/privacy
coverage:
  checked: '2026-12-24'
  detail: Travo's site www.travoai.com is a JavaScript-rendered brokerage front page whose sitemap lists only insights, properties, login, privacy and terms (insights and properties render a sign-in form), no docs host exists, api.travoai.com answers 404 at its root, and the privacy policy and terms describe a login-only B2B data service with no API or developer program.
  evidence:
  - status: 200
    url: https://www.travoai.com/
  - status: 200
    url: https://www.travoai.com/sitemap.xml
  - status: 200
    url: https://www.travoai.com/insights
  - status: 404
    url: https://api.travoai.com/
  - status: 404
    url: https://www.travoai.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Travo (TravoAI, Inc., a Delaware corporation) is a San Francisco, Y Combinator-backed AI-native commercial real estate brokerage. Its AI brings together ownership and operating data on each property, the people involved and the terms they are likely to accept, and its brokers use that insight to match buyers, price sales and close deals. The platform is a login-only web application; Travo publishes no public API, developer portal or documentation.
layout: provider
modified: '2026-12-24'
name: Travo
nav: Providers
network: true
overview: Travo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Commercial Real Estate, Real Estate, Brokerage, and Artificial Intelligence.
random_paper: 36
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.02
      facet: regulatory
      mean: 20.6
      score: 13.8
      weight: 0.15
    base: 10.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.98
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 13.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Travo Domain Security
  slug: travo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: travo
tags:
- Company
- Commercial Real Estate
- Real Estate
- Brokerage
- Artificial Intelligence
- Property Data
website: https://www.travoai.com/
---
