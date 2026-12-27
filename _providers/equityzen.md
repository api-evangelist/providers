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
- group: auth
  href: https://artifacts.apis.io/equityzen/security/equityzen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/equityzen-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://equityzen.com
- group: company
  title: ''
  type: Blog
  url: https://equityzen.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://help.equityzen.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/EquityZen
- group: start
  title: ''
  type: SignUp
  url: https://equityzen.com/accounts/register/
- group: start
  title: ''
  type: Login
  url: https://equityzen.com/accounts/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://equityzen.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://equityzen.com/privacy/
created: '2026-07-17'
description: EquityZen is a New York-based financial technology platform and marketplace for investing in shares of private, late-stage, venture-backed companies before they IPO. Founded in 2013, it connects accredited investors seeking access to pre-IPO equity with employees and early shareholders of private companies who are looking for liquidity, transacting through EquityZen-managed funds and secondary-market share sales. The platform handles the sourcing, legal, and administrative work of private-company share transfers. EquityZen publishes no public developer API, SDK, or documented API surface; this profile captures its company identity and domain-security posture for the API Evangelist network.
image: https://dioguwdgf472v.cloudfront.net/equityzen/img/equityzen-logo/equityzen-logo-symbol-only.png
layout: provider
modified: '2026-07-19'
name: EquityZen
nav: Providers
network: true
overview: 'EquityZen is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Private Markets, Pre-IPO, Secondary Market, and Investing.


  EquityZen''s developer surface includes engineering blog, support, signup flow, and 6 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.56
  coverage:
    artifact_dirs: 6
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
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/equityzen/equityzen-2026-07-25T213556.png
security:
- kind: domain-security
  name: EquityZen Domain Security
  slug: equityzen-domain-security
  summary_line: TLSv1.3 · DMARC
slug: equityzen
tags:
- Company
- Private Markets
- Pre-IPO
- Secondary Market
- Investing
- Fintech
- Equity
- Accredited Investors
website: https://equityzen.com
---
