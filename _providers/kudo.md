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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: KUDO provides a regulated forex and CFD trading platform with APIs for market data and account management.
  name: KUDO API
  slug: kudo-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/kudo/well-known/kudo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kudo-well-known.yml
- group: other
  href: https://artifacts.apis.io/kudo/hosts/kudo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kudo-hosts.yml
- group: other
  href: https://artifacts.apis.io/kudo/vendors/kudo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kudo-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kudo.com/en/legal/policies/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://support.kudo.com/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kudo.com/en/legal/policies/privacy-policy
- group: start
  title: ''
  type: GettingStarted
  url: https://kudo.com/en/get-started
- group: auth
  href: https://artifacts.apis.io/kudo/security/kudo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kudo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kudo.com/
coverage:
  checked: '2026-12-05'
  detail: Developer documentation pages are rendered via JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://portal.kudo.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-05'
description: KUDO is a regulated forex and CFD broker offering a trading platform for retail investors. Headquartered in Mauritius with additional offices in the United Arab Emirates and Cyprus, KUDO provides access to a wide range of markets including forex, stocks, commodities, and indices. The company emphasizes regulatory compliance, client fund protection, and a suite of educational tools such as Kudo Academy and expert analysis. It serves clients globally through web, mobile, and MetaTrader5 platforms, offering standard, pro, and demo account types.
layout: provider
modified: '2026-12-05'
name: KUDO
nav: Providers
network: true
overview: 'KUDO is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Foreign Exchange, CFD, Trading, and Brokerage.


  KUDO''s developer surface includes support, getting-started guide, and 7 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 20.6
      score: 15.4
      weight: 0.15
    base: 12.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.24
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 53.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mauritius
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kudo/kudo-2026-12-08T223748.png
security:
- kind: domain-security
  name: KUDO Domain Security
  slug: kudo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kudo
tags:
- Finance
- Foreign Exchange
- CFD
- Trading
- Brokerage
website: https://kudo.com/
---
