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
- group: company
  title: ''
  type: Website
  url: https://sarwa.co
- group: company
  title: ''
  type: Blog
  url: https://sarwa.co/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://sarwa.co/en/pricing
- group: start
  title: ''
  type: SignUp
  url: https://sarwa.co/register
- group: start
  title: ''
  type: Login
  url: https://sarwa.co/login
- group: operate
  title: ''
  type: Support
  url: https://help.sarwa.co/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sarwa.co/privacy-policy
- group: auth
  href: https://artifacts.apis.io/sarwa/security/sarwa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sarwa-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sarwa/security/sarwa-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sarwa-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://sarwa.co/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/sarwa/well-known/sarwa-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sarwa-security.txt
- group: agent
  href: https://artifacts.apis.io/sarwa/well-known/sarwa-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sarwa-well-known.yml
- group: other
  href: https://artifacts.apis.io/sarwa/privacy/sarwa-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sarwa-privacy-policy.yml
created: '2026-07-17'
description: Sarwa is a UAE-based fintech platform and mobile app that lets everyday investors trade U.S. stocks and ETFs, invest passively through managed portfolios, and save in high-yield accounts, all in one place. The company is regulated by the Financial Services Regulatory Authority (FSRA) of the Abu Dhabi Global Market (ADGM) and operates as Sarwa Digital Wealth (Capital) Limited. Sarwa is a portfolio company of 500 Global and offers consumer products (Sarwa Trade, Sarwa Invest, Sarwa Save) through its web and mobile apps; it does not currently publish a public developer API. This profile captures the company's public identity, security posture, and web properties for the API Evangelist network.
image: https://cdn.sarwa.co/static/rebrand/meta/sarwa-web.png
layout: provider
modified: '2026-07-21'
name: Sarwa
nav: Providers
network: true
overview: 'Sarwa is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Investing, Wealth Management, and Robo-Advisor.


  Sarwa''s developer surface includes engineering blog, pricing, signup flow, support, and 9 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.36
      facet: regulatory
      mean: 20.6
      score: 18.2
      weight: 0.15
    base: 12.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.08
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-arab-emirates
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 12.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 18.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sarwa/sarwa-2026-09-02T154419.png
security:
- kind: domain-security
  name: Sarwa Domain Security
  slug: sarwa-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Sarwa Vulnerability Disclosure
  slug: sarwa-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: sarwa
tags:
- Company
- Fintech
- Investing
- Wealth Management
- Robo-Advisor
- Stock Trading
- Savings
- United Arab Emirates
- ADGM
website: https://sarwa.co
---
