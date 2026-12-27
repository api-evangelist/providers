---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
- group: commercial
  title: ''
  type: Pricing
  url: https://itunes.apple.com/lookup?id=1593417965
- group: company
  title: ''
  type: Blog
  url: https://www.oneblinc.com/blog/
- group: company
  title: ''
  type: Website
  url: https://www.oneblinc.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.oneblinc.com/sign-up
- group: operate
  title: ''
  type: Support
  url: https://oneblinc.zendesk.com/hc/en-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OneBlinc
- group: auth
  title: ''
  type: Compliance
  url: https://www.oneblinc.com/compliance
- group: operate
  title: ''
  type: StatusPage
  url: https://status.oneblinc.com/
- group: design
  href: https://artifacts.apis.io/oneblinc/lifecycle/oneblinc-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/oneblinc-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/oneblinc/conformance/oneblinc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oneblinc-conformance.yml
- group: auth
  href: https://artifacts.apis.io/oneblinc/security/oneblinc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oneblinc-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/oneblinc/plans/oneblinc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oneblinc-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/oneblinc/rate-limits/oneblinc-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/oneblinc-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/oneblinc/llms/oneblinc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oneblinc-llms.txt
coverage:
  checked: '2026-08-26'
  detail: OneBlinc ships only end-user mobile and web apps — its Next.js route manifest lists no /developers, /api or /docs route, its GitHub org has zero public repositories, and its one business product (BlincFy income verification) is sold behind a "Schedule a Demo" form; api.oneblinc.com is a real origin but returns a 0-byte HTTP 404 on every discovery path, so it is a private app backend, not a published API.
  evidence:
  - status: 404
    url: https://api.oneblinc.com/openapi.json
  - status: 404
    url: https://api.oneblinc.com/graphql
  - status: 200
    url: https://api.github.com/orgs/OneBlinc/repos
  - status: 200
    url: https://www.oneblinc.com/products/blinc-fy
  reason: no-developer-program
  state: none
created: '2026-08-26'
description: OneBlinc is a US consumer fintech that provides cash advances, credit-building and financial-wellness products to public-sector, healthcare and other essential workers who are underserved by traditional banks. Its consumer products are delivered through the OneBlinc / BlincAdvance mobile apps — BlincAdvance (paycheck advances from $50 up to $250 on an $8.99/month subscription, with an optional paid instant-deposit tier), BlincBoost (a credit-building subscription), BlincShield and BlincEarn — and a legacy installment-loan product originated by BlincLoans, Inc. that is not currently accepting new applications. Its one business-facing product, BlincFy, sells customer-permissioned income and employment verification data and analytics, but is sold through a "Schedule a Demo" sales motion with no public developer documentation. OneBlinc publishes no public API, developer portal, SDK or machine-readable specification; api.oneblinc.com is a private backend for its own mobile clients.
image: https://www.oneblinc.com/images/meta-logo.png
layout: provider
modified: '2026-10-06'
name: OneBlinc
nav: Providers
network: true
overview: 'OneBlinc is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Fintech, Consumer Lending, and Cash Advance.


  OneBlinc''s developer surface includes pricing, engineering blog, signup flow, support, and 10 more developer resources.'
plans:
- name: OneBlinc Plans Pricing
  plan_count: 3
  slug: oneblinc-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: OneBlinc Rate Limits
  slug: oneblinc-rate-limits
score:
  band: emerging
  composite: 18.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.66
      facet: regulatory
      mean: 20.4
      score: 9.3
      weight: 0.15
    base: 20.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.59
  coverage:
    artifact_dirs: 14
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 18.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/oneblinc/oneblinc-2026-09-02T150845.png
security:
- kind: domain-security
  name: OneBlinc Domain Security
  slug: oneblinc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: oneblinc
tags:
- Company
- Financial Services
- Fintech
- Consumer Lending
- Cash Advance
- Earned Wage Access
- Credit Building
- Income Verification
- Mobile Banking
- United States
website: https://www.oneblinc.com/
---
