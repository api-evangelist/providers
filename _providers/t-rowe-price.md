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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/t-rowe-price/security/t-rowe-price-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/t-rowe-price-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/t-rowe-price/security/t-rowe-price-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/t-rowe-price-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.troweprice.com/
- group: company
  title: ''
  type: Investor Relations
  url: https://investors.troweprice.com/
- group: company
  title: ''
  type: Individual Investors
  url: https://www.troweprice.com/personal-investing/
- group: other
  title: ''
  type: Institutional
  url: https://www.troweprice.com/institutional/
- group: commercial
  title: ''
  type: Retirement Plan Services
  url: https://www.troweprice.com/retirement-plan-services/en/home.html
- group: start
  title: ''
  type: Client Portal
  url: https://www.troweprice.com/institutional/us/en/lp/client-portal.html
- group: other
  title: ''
  type: Mobile App
  url: https://apps.apple.com/us/app/t-rowe-price-personal/id534586266
- group: company
  title: ''
  type: Blog
  url: https://www.troweprice.com/personal-investing/resources/insights/
created: '2026-03-24'
description: 'T. Rowe Price is a global asset management firm (NYSE: TROW) offering a broad range of investment management strategies and retirement solutions to individuals, advisors, institutions, and retirement plan sponsors. Founded in 1937, the firm manages mutual funds, ETFs, separate accounts, and retirement plans including 401(k) services. T. Rowe Price does not offer a public REST API but provides institutional client portals, data feeds, and integrations with retirement recordkeeping platforms and open banking aggregators such as Plaid and Finicity.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/t-rowe-price.png
layout: provider
modified: '2026-05-03'
name: T. Rowe Price
nav: Providers
network: true
overview: 'T. Rowe Price is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Asset Management, Investment Management, Retirement, Finance, and Mutual Funds.


  T. Rowe Price''s developer surface includes engineering blog and 9 more developer resources.'
press:
- date: ''
  title: New T. Rowe Price Podcast Episode Examines The Future ...
  url: https://www.troweprice.com/en/uk/press/2026/press-release--new-t--rowe-price-podcast-episode-examines-the-fu
- date: ''
  title: Artificial Intelligence (AI) Insights
  url: https://www.troweprice.com/en/nl/artificial-intelligence-insights
- date: ''
  title: Exploring The Future Of Connectivity, AI, And Disruption ...
  url: https://www.troweprice.com/en/uk/press/2026/press-release--exploring-the-future-of-connectivity--ai--and-dis
- date: ''
  title: T. ROWE PRICE EXPLORES ARTIFICIAL INTELLIGENCE ...
  url: https://www.prnewswire.com/news-releases/t-rowe-price-explores-artificial-intelligence-and-its-impact-with-openais-cfo-sarah-friar-302578252.html
- date: ''
  title: Newsroom
  url: https://www.troweprice.com/en/us/press
random_paper: 22
score:
  band: minimal
  composite: 5.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.92
      facet: regulatory
      mean: 20.6
      score: 14.5
      weight: 0.15
    base: 6.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.6
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 5.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 14.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/t-rowe-price/t-rowe-price-2026-06-20T194842.png
security:
- kind: domain-security
  name: T. Rowe Price Domain Security
  slug: t-rowe-price-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: T. Rowe Price Vulnerability Disclosure
  slug: t-rowe-price-vulnerability-disclosure
  summary_line: Bugcrowd
slug: t-rowe-price
tags:
- Asset Management
- Investment Management
- Retirement
- Finance
- Mutual Funds
- ETFs
- 401k
- Institutional Investing
- Fortune 1000
website: https://www.troweprice.com/
---
