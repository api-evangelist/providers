---
access_model:
  confidence: low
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
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/fnality-international/security/fnality-international-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fnality-international-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/fnality-international/llms/fnality-international-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fnality-international-llms.txt
- group: commercial
  href: https://artifacts.apis.io/fnality-international/plans/fnality-international-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fnality-international-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fnality-international/rate-limits/fnality-international-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fnality-international-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://fnality.com/
- group: company
  title: ''
  type: About
  url: https://fnality.com/about-us
- group: company
  title: ''
  type: Blog
  url: https://fnality.com/news
- group: company
  title: ''
  type: BlogRSS
  url: https://fnality.com/feed
- group: operate
  title: ''
  type: Support
  url: https://fnality.com/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fnality.com/privacy-policy
- group: other
  title: ''
  type: CookiePolicy
  url: https://fnality.com/cookie-policy
- group: company
  title: ''
  type: Careers
  url: https://fnality.com/work-with-us
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fnality
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/fnality
- group: other
  title: ''
  type: SecondaryMarket
  url: https://www.hiive.com/securities/fnality-international-stock
- group: other
  href: https://artifacts.apis.io/fnality-international/privacy/fnality-international-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fnality-international-privacy-policy.yml
coverage:
  checked: '2026-08-16'
  detail: Fnality's only technical documentation lives in an Archbee space at docs.fnality.com that answers HTTP 200 with a "Get a magic link to access space with your account — this is a password or guest account protected space" login shell instead of content, and every other candidate API host (api., developer., portal.fnality.com) returns NXDOMAIN, so the participant integration contract is reachable only by admitted institutions.
  evidence:
  - status: 200
    url: https://docs.fnality.com/
  - status: 200
    url: https://docs.fnality.com/openapi.json
  - status: 404
    url: https://fnality.com/openapi.json
  - status: 404
    url: https://fnality.com/.well-known/api-catalog
  reason: partner-login
  state: gated
created: '2026-08-16'
description: Fnality International is a London-headquartered financial market infrastructure company that builds and operates distributed-ledger wholesale payment systems settling in tokenised central bank money. Backed by a consortium of 24 global financial institutions — including Banco Santander, BNY, Barclays, BNP Paribas, Citi, Goldman Sachs, State Street and UBS — Fnality launched the Sterling Fnality Payment System (£FnPS) in 2024 as the first regulated DLT-based payment system supervised by the Bank of England, with US Dollar and Euro payment systems in development. The systems run on private Ethereum networks, giving participant banks 24/7 availability, real-time atomic and PvP settlement, programmable money and T+0 cross-border liquidity movement. Fnality Services is the operational and product-delivery arm that licenses software to participants and runs inter-system arrangements. Technical documentation for participants is hosted in a credential-gated Archbee space at docs.fnality.com;
  Fnality publishes no public developer portal, API reference or machine-readable specification.
image: https://fnality.com/wp-content/uploads/2024/06/logo.svg
layout: provider
modified: '2026-08-16'
name: Fnality International
nav: Providers
network: true
overview: 'Fnality International is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Financial Services, Settlement, and Wholesale Banking.


  Fnality International''s developer surface includes engineering blog, support, and 14 more developer resources.'
plans:
- name: Fnality International Plans Pricing
  plan_count: 0
  slug: fnality-international-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: Fnality International Rate Limits
  slug: fnality-international-rate-limits
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 19.5
      score: 4.4
      weight: 0.15
    base: 8.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.52
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 6.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fnality-international/fnality-international-2026-09-02T145531.png
security:
- kind: domain-security
  name: Fnality International Domain Security
  slug: fnality-international-domain-security
  summary_line: TLSv1.3
slug: fnality-international
tags:
- Company
- Payments
- Financial Services
- Settlement
- Wholesale Banking
- Distributed Ledger
- Blockchain
- Financial Market Infrastructure
- Tokenisation
- Central Bank Money
- Liquidity Management
- Capital Markets
website: https://fnality.com/
---
