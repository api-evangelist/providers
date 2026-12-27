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
- group: company
  title: ''
  type: Website
  url: https://facet.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://facet.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://facet.com/get-started/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://facet.com/legal-documents/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://facet.com/privacy-notice/
- group: operate
  title: ''
  type: Support
  url: https://facet.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://facet.com/learn/library/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Facet-Wealth
- group: agent
  href: https://artifacts.apis.io/facet-wealth/llms/facet-wealth-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/facet-wealth-llms.txt
- group: commercial
  href: https://artifacts.apis.io/facet-wealth/plans/facet-wealth-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/facet-wealth-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/facet-wealth/rate-limits/facet-wealth-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/facet-wealth-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/facet-wealth/security/facet-wealth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/facet-wealth-domain-security.yml
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/facet-wealth_stock/
- group: commercial
  href: https://artifacts.apis.io/facet-wealth/terms/facet-wealth-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/facet-wealth-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/facet-wealth/privacy/facet-wealth-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/facet-wealth-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/facet-wealth/eligibility/facet-wealth-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/facet-wealth-eligibility.yml
coverage:
  checked: '2026-08-12'
  detail: 'Facet sells human financial advice, not software: its one live JSON host (api.facet.com) is the private backend for its own member application and returns plain-text 404s on every spec path, the marketing site is WordPress with no developer section in its sitemap, and the only machine-readable document Facet publishes — facet.com/llms.txt — describes the advisory service and never mentions an API.'
  evidence:
  - status: 200
    url: https://api.facet.com/
  - status: 404
    url: https://api.facet.com/openapi.json
  - status: 404
    url: https://api.facet.com/.well-known/agent-card.json
  - status: 200
    url: https://facet.com/llms.txt
  - status: 200
    url: https://facet.com/pricing/
  reason: no-developer-program
  state: none
created: '2026-08-12'
description: 'Facet (also known as Facet Wealth) is a national SEC-registered investment advisor and financial planning firm founded in 2016 and headquartered in Baltimore, Maryland. Facet delivers fiduciary, product-agnostic financial advice through a flat annual membership rather than an assets-under-management fee, pairing a proprietary technology platform with CERTIFIED FINANCIAL PLANNER professionals. Membership covers comprehensive financial planning, investment management, retirement planning, tax strategy and filing, equity compensation planning, insurance guidance, education planning, and estate planning delivered in partnership with Wealth.com. Facet is a direct-to-consumer advisory service: it publishes no public developer program, API documentation, or machine-readable contract.'
image: https://facet.com/wp-content/uploads/2023/02/Facet_logo_rgb_pos-min.png
layout: provider
modified: '2026-08-12'
name: Facet Wealth
nav: Providers
network: true
overview: 'Facet Wealth is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Financial Planning, Wealth Management, and Investment Management.


  Facet Wealth''s developer surface includes pricing, signup flow, support, engineering blog, and 12 more developer resources.'
plans:
- name: Facet Wealth Plans Pricing
  plan_count: 3
  slug: facet-wealth-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: Facet Wealth Rate Limits
  slug: facet-wealth-rate-limits
score:
  band: emerging
  composite: 21.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 22.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.36
  coverage:
    artifact_dirs: 13
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 21.4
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
screenshot: https://apis.io/screenshots/facet-wealth/facet-wealth-2026-09-02T145457.png
security:
- kind: domain-security
  name: Facet Wealth Domain Security
  slug: facet-wealth-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: facet-wealth
tags:
- Company
- Financial Services
- Financial Planning
- Wealth Management
- Investment Management
- Retirement Planning
- Tax Planning
- Registered Investment Advisor
- Personal Finance
website: https://facet.com/
---
