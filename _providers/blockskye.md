---
access_model:
  confidence: low
  gated_conflict: 'x-api-posture: private but 1 published API entry'
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
- description: 'Live production API host operated by Blockskye, discovered by probe. The host answers as a Fastify service behind AWS API Gateway: GET /health returns 200 with a JSON status/bootId payload, every othe'
  name: Blockskye API
  slug: blockskye-api
artifact_total: 3
common:
- group: operate
  href: https://artifacts.apis.io/blockskye/rate-limits/blockskye-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/blockskye-rate-limits.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.blockskye.com/latestnews?format=rss
- group: company
  title: ''
  type: Website
  url: https://www.blockskye.com/
- group: other
  title: ''
  type: Platform
  url: https://www.blockskye.com/blockskye-platform
- group: company
  title: ''
  type: About
  url: https://www.blockskye.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.blockskye.com/latestnews
- group: operate
  title: ''
  type: Support
  url: https://www.blockskye.com/contact
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.blockskye.com/support/home
- group: start
  title: ''
  type: Login
  url: https://horizon.blockskye.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.blockskye.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.blockskye.com/privacy-policy
- group: company
  title: ''
  type: Careers
  url: https://www.blockskye.com/careers
- group: other
  title: ''
  type: Glossary
  url: https://www.blockskye.com/glossary
- group: build
  title: ''
  type: Library
  url: https://www.blockskye.com/resources/library
- group: auth
  href: https://artifacts.apis.io/blockskye/security/blockskye-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blockskye-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/blockskye/llms/blockskye-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/blockskye-llms.txt
- group: commercial
  href: https://artifacts.apis.io/blockskye/terms/blockskye-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/blockskye-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/blockskye/privacy/blockskye-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/blockskye-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/blockskye/eligibility/blockskye-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/blockskye-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/blockskye/data-license/blockskye-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/blockskye-data-license.yml
coverage:
  checked: '2026-08-07'
  detail: Blockskye runs a live production API at api.blockskye.com whose /health endpoint answers 200 anonymously, but the only Blockskye documentation that exists sits in a Freshworks-backed knowledge base where /support/solutions chains 302 to /support/home to /support/login and out to a blockskye.myfreshworks.com OAuth authorize URL, so the reference is reachable only by an existing customer tenant.
  evidence:
  - status: 302
    url: https://support.blockskye.com/support/solutions
  - status: 302
    url: https://support.blockskye.com/support/login
  - status: 200
    url: https://api.blockskye.com/health
  - status: 404
    url: https://api.blockskye.com/openapi.json
  - status: 404
    url: https://api.blockskye.com/documentation/json
  - status: 404
    url: https://www.blockskye.com/llms.txt
  - status: 404
    url: https://www.blockskye.com/.well-known/security.txt
  - status: 200
    url: https://horizon.blockskye.com/login
  reason: customer-only-docs
  state: gated
created: '2026-08-07'
description: 'Blockskye is an enterprise travel management and payments platform for large corporate travel programs, founded in 2017 and headquartered in New York. It combines a consumer-grade online booking tool sourced through direct supplier and NDC connectivity, BMAX direct settlement that wires a customer''s ERP straight to travel suppliers so booked travel bypasses corporate cards and expense reports, B360 for capturing personal co-brand card loyalty on business trips while holding policy compliance, and real-time reporting across every booking channel, with transactions recorded to a tamper-resistant distributed ledger. Blockskye delivers an end-to-end corporate travel solution in partnership with KAYAK for Business. The platform is sold and operated as an enterprise service: the booking, servicing and settlement application runs at horizon.blockskye.com behind a customer login and the knowledge base sits behind a Freshworks OAuth login. Blockskye operates a live production API host
  at api.blockskye.com but publishes no public developer portal, API reference, or machine-readable API contract.'
image: https://static1.squarespace.com/static/68efa9e7e26dde07bc4331ce/t/690a135f62cc1b156338a90e/1778097079157/SEOblockskye.jpg?format=1500w
layout: provider
modified: '2026-10-06'
name: Blockskye
nav: Providers
network: true
overview: 'Blockskye is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Corporate Travel, Travel Management, Payments, and Settlement.


  Blockskye''s developer surface includes engineering blog, support, and 18 more developer resources.'
random_paper: 7
rate_limits:
- limit_count: 1
  name: Blockskye Rate Limits
  slug: blockskye-rate-limits
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 19.5
      score: 8.8
      weight: 0.15
    base: 18.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.96
  coverage:
    artifact_dirs: 11
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 66.1
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 17.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/blockskye/blockskye-2026-08-07T162631.png
security:
- kind: domain-security
  name: Blockskye Domain Security
  slug: blockskye-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: blockskye
tags:
- Travel
- Corporate Travel
- Travel Management
- Payments
- Settlement
- Expense Management
- Booking
- Blockchain
- Distributed Ledger
- Enterprise
website: https://www.blockskye.com/
---
