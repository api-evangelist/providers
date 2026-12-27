---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/elphinstone-inc/plans/elphinstone-inc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/elphinstone-inc-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/elphinstone-inc/hosts/elphinstone-inc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/elphinstone-inc-hosts.yml
- group: auth
  href: https://artifacts.apis.io/elphinstone-inc/security/elphinstone-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elphinstone-inc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://elphinstone.us/
- group: operate
  title: ''
  type: Support
  url: https://elphinstone.us/contact/
- group: other
  title: ''
  type: Leadership
  url: https://elphinstone.us/team/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://elphinstone.us/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://archive.elphinstone.us/legal/
- group: start
  title: ''
  type: Login
  url: https://webapp.elphinstone.us/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/elphinstonecap/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/elphinstonecap
coverage:
  checked: '2026-12-15'
  detail: Elphinstone (elphinstone.us) is an investment adviser whose site, legacy archive.elphinstone.us and client login at webapp.elphinstone.us link no API, docs or developer portal, and no OpenAPI/AsyncAPI/GraphQL/MCP contract answered on any of those hosts or api.elphinstone.us.
  evidence:
  - status: 200
    url: https://elphinstone.us/
  - status: 200
    url: https://archive.elphinstone.us/
  - status: 200
    url: https://webapp.elphinstone.us/
  reason: no-developer-program
  state: none
created: '2026-12-15'
description: Elphinstone, Inc. is an SEC-registered investment adviser based in New York (SEC CRD/IARD firm 311264), founded in 2020 by Farooq Tirmizi and Uzair Mahmud and backed by Y Combinator. It provides investment advice and planning for individuals and families, with a fee-at-risk arrangement for qualified clients in which its 1% advisory fee shrinks in proportion if it fails to deliver at least twice the fee in value through returns above a blended index or taxes saved. It is launching a retirement service offering access to private assets from tax-advantaged accounts such as IRAs, and it began by building 401(k)-style retirement plans for employers in Pakistan. It publishes no public developer API.
image: https://elphinstone.us/og-image.png
layout: provider
modified: '2026-12-15'
name: Elphinstone, Inc.
nav: Providers
network: true
overview: 'Elphinstone, Inc. is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Investment Advisory, Wealth Management, and Retirement.


  Elphinstone, Inc.''s developer surface includes support and 10 more developer resources.'
plans:
- name: Elphinstone, Inc. Plans Pricing
  plan_count: 1
  slug: elphinstone-inc-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: Elphinstone, Inc. Rate Limits
  slug: elphinstone-inc-rate-limits
score:
  band: emerging
  composite: 14.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    base: 14.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.15
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.7
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Elphinstone, Inc. Domain Security
  slug: elphinstone-inc-domain-security
  summary_line: TLSv1.3 · HSTS
slug: elphinstone-inc
tags:
- Company
- Financial Services
- Investment Advisory
- Wealth Management
- Retirement
- Fintech
- Y Combinator
website: https://elphinstone.us/
---
