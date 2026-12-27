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
- group: commercial
  href: https://artifacts.apis.io/truehold/plans/truehold-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/truehold-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/truehold/rate-limits/truehold-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/truehold-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/truehold/llms/truehold-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/truehold-llms.txt
- group: auth
  href: https://artifacts.apis.io/truehold/security/truehold-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/truehold-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.truehold.com/
- group: company
  title: ''
  type: About
  url: https://www.truehold.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.truehold.com/post
- group: company
  title: ''
  type: News
  url: https://www.truehold.com/news
- group: operate
  title: ''
  type: Support
  url: https://www.truehold.com/faqs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.truehold.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.truehold.com/privacy
- group: other
  title: ''
  type: Licensing
  url: https://www.truehold.com/licensing
- group: start
  title: ''
  type: CustomerPortal
  url: https://my.truehold.com/
- group: company
  title: ''
  type: Careers
  url: https://www.truehold.com/work-with-us
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/truehold
- group: other
  title: ''
  type: Email
  url: mailto:hello@truehold.com
- group: other
  title: ''
  type: SecondaryMarketListing
  url: https://www.hiive.com/securities/truehold-stock
- group: commercial
  href: https://artifacts.apis.io/truehold/terms/truehold-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/truehold-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/truehold/privacy/truehold-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/truehold-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/truehold/eligibility/truehold-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/truehold-eligibility.yml
coverage:
  checked: '2026-08-30'
  detail: Truehold buys and rents back houses and originates investor loans; its entire public surface is a Next.js marketing site plus two authenticated customer applications, and /openapi.json, /swagger.json, /api-docs, /docs, /llms.txt, /apis.json and all seven /.well-known paths return 404 on every one of www., my. and app.truehold.com while api., developer. and docs.truehold.com do not resolve at all.
  evidence:
  - status: 404
    url: https://www.truehold.com/openapi.json
  - status: 404
    url: https://www.truehold.com/.well-known/agent-card.json
  - status: 404
    url: https://app.truehold.com/openapi.json
  - status: 0
    url: https://api.truehold.com/openapi.json
  - status: 200
    url: https://api.github.com/orgs/Truehold/repos
  reason: not-a-software-company
  state: none
created: '2026-08-30'
description: Truehold is a St. Louis, Missouri-founded residential real estate company that buys homes from owners and rents them back to those same owners through a residential sale-leaseback, letting a homeowner convert home equity into cash without moving. Launched in 2021, the company expanded across the Midwest and into the South and Southwest, and in 2025 added Truehold Financial, a Jacksonville, Florida-based lending arm offering DSCR loans, fix-and-flip financing and other investor lending products. Truehold also transacts portfolio sales and multifamily sales with real estate investors. Its public surface is a marketing and lead-generation website plus two authenticated web applications for customers and borrowers; it publishes no developer program, no API documentation and no machine-readable API contract.
image: https://www.truehold.com/assets/og/truehold-og.png
layout: provider
modified: '2026-08-30'
name: Truehold
nav: Providers
network: true
overview: 'Truehold is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, Residential Real Estate, Sale-Leaseback, and Home Equity.


  Truehold''s developer surface includes engineering blog, product news, support, and 17 more developer resources.'
plans:
- name: Truehold Plans Pricing
  plan_count: 0
  slug: truehold-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: Truehold Rate Limits
  slug: truehold-rate-limits
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 12.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.17
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/truehold/truehold-2026-09-02T164349.png
security:
- kind: domain-security
  name: Truehold Domain Security
  slug: truehold-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: truehold
tags:
- Company
- Real Estate
- Residential Real Estate
- Sale-Leaseback
- Home Equity
- Property Investment
- Lending
- Financial Services
website: https://www.truehold.com/
---
