---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.0
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: Internal REST API powering Wealthfront's automated portfolio management service. Supports account creation, portfolio configuration, risk assessment, automated rebalancing, and tax-loss harvesting for
  name: Wealthfront Automated Investing API
  slug: automated-investing-api
- description: Automated tax optimization service providing daily tax-loss harvesting, direct indexing at the stock level for accounts over $100,000, and Smart Beta factor weighting for accounts over $500,000. The s
  name: Wealthfront Tax Optimization API
  slug: tax-optimization-api
- description: High-yield cash management account API supporting deposits, withdrawals, transfers, bill pay, and debit card management. Offers 3.30% base APY with FDIC insurance up to $8 million through deposits swe
  name: Wealthfront Cash Account API
  slug: cash-account-api
- description: External account linking and data aggregation platform that connects Wealthfront with third-party financial institutions via vendors such as Plaid and Finicity. Handles authentication on behalf of cli
  name: Wealthfront Account Linking API
  slug: account-linking-api
- description: 'Financial planning and retirement projection API powering Wealthfront''s Path product. Aggregates linked external accounts, models retirement scenarios, and provides personalized projections for goals '
  name: Wealthfront Financial Planning API (Path)
  slug: financial-planning-api
artifact_total: 11
common:
- group: auth
  href: https://artifacts.apis.io/wealthfront/security/wealthfront-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wealthfront-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wealthfront/security/wealthfront-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wealthfront-domain-security.yml
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/wealthfront/refs/heads/main/plans/plans.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/wealthfront/refs/heads/main/rate-limits/rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/wealthfront/refs/heads/main/finops/finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.wealthfront.com
- group: company
  title: ''
  type: EngineeringBlog
  url: https://eng.wealthfront.com
- group: build
  title: ''
  type: GitHub
  url: https://github.com/wealthfront
- group: commercial
  title: ''
  type: Pricing
  url: https://www.wealthfront.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.wealthfront.com/blog
- group: operate
  title: ''
  type: Support
  url: https://support.wealthfront.com
- group: operate
  title: ''
  type: Contact
  url: https://www.wealthfront.com/contact-us
- group: other
  title: ''
  type: Research
  url: https://research.wealthfront.com
- group: auth
  title: ''
  type: Security
  url: https://www.wealthfront.com/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wealthfront.com/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wealthfront.com/privacy
created: 2026-06-13
description: Wealthfront is an automated investment service offering REST APIs and integrations for portfolio management, financial planning, tax optimization, direct indexing, and cash account management. Founded in 2008 and headquartered in Palo Alto, California, Wealthfront manages approximately $95 billion in assets for over 1.4 million clients as of 2026. The platform provides automated investing with tax-loss harvesting, direct indexing for accounts over $100,000, high-yield cash management accounts with FDIC insurance up to $8 million, and stock investing with no advisory fees. Wealthfront went public on Nasdaq (WLTH) in December 2025.
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wealthfront.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.wealthfront.com over HTTP.
  name: Wealthfront MCP Server
  slug: wealthfront
modified: '2026-06-13'
name: Wealthfront
nav: Providers
network: true
overview: 'Wealthfront is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Investment, Portfolio Management, Tax Optimization, and Robo-Advisor.


  Wealthfront''s developer surface includes GitHub presence, pricing, engineering blog, support, and 12 more developer resources.'
plans:
- name: Plans
  plan_count: 6
  slug: plans
random_paper: 38
rate_limits:
- limit_count: 3
  name: Rate Limits
  slug: rate-limits
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    base: 17.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.34
  coverage:
    artifact_dirs: 11
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 71.7
    operational_transparency: 21.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 18.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wealthfront/wealthfront-2026-06-20T201308.png
security:
- kind: domain-security
  name: Wealthfront Domain Security
  slug: wealthfront-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Wealthfront Vulnerability Disclosure
  slug: wealthfront-vulnerability-disclosure
  summary_line: Bugcrowd
slug: wealthfront
tags:
- Finance
- Investment
- Portfolio Management
- Tax Optimization
- Robo-Advisor
- Wealth Management
- Cash Management
- Direct Indexing
- Financial Planning
- Fintech
website: https://www.wealthfront.com
---
