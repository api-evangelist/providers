---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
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
    dynamic_client_registration: true
    error_semantics: documented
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The private HTTP API behind the Micro Connect Open Platform (滴灌通开放平台), the enterprise console brands and merchants use to register, submit daily revenue and order detail reports, review data, manage a
  name: Micro Connect Open Platform API
  slug: micro-connect-open-platform
artifact_total: 6
common:
- group: company
  title: ''
  type: Website
  url: https://www.microconnect.com/
- group: company
  title: ''
  type: Blog
  url: https://www.microconnect.com/news
- group: company
  title: ''
  type: BlogRSS
  url: https://www.microconnect.com/rss.xml
- group: operate
  title: ''
  type: Support
  url: https://www.microconnect.com/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://mcex.mo/en/guide/market/fee
- group: agent
  href: https://artifacts.apis.io/micro-connect/well-known/micro-connect-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/micro-connect-well-known.yml
- group: auth
  href: https://artifacts.apis.io/micro-connect/authentication/micro-connect-authentication.yml
  title: ''
  type: Authentication
  url: authentication/micro-connect-authentication.yml
- group: auth
  href: https://artifacts.apis.io/micro-connect/scopes/micro-connect-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/micro-connect-scopes.yml
- group: design
  href: https://artifacts.apis.io/micro-connect/conformance/micro-connect-conformance.yml
  title: ''
  type: Conformance
  url: conformance/micro-connect-conformance.yml
- group: auth
  href: https://artifacts.apis.io/micro-connect/conformance/micro-connect-conformance.yml
  title: ''
  type: Compliance
  url: conformance/micro-connect-conformance.yml
- group: auth
  href: https://artifacts.apis.io/micro-connect/security/micro-connect-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/micro-connect-domain-security.yml
- group: design
  href: https://artifacts.apis.io/micro-connect/lifecycle/micro-connect-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/micro-connect-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/micro-connect/conventions/micro-connect-conventions.yml
  title: ''
  type: Conventions
  url: conventions/micro-connect-conventions.yml
- group: design
  href: https://artifacts.apis.io/micro-connect/errors/micro-connect-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/micro-connect-problem-types.yml
- group: build
  href: https://artifacts.apis.io/micro-connect/packages/micro-connect-packages.yml
  title: ''
  type: Packages
  url: packages/micro-connect-packages.yml
- group: commercial
  href: https://artifacts.apis.io/micro-connect/plans/micro-connect-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/micro-connect-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/micro-connect/rate-limits/micro-connect-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/micro-connect-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/micro-connect/llms/micro-connect-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/micro-connect-llms.txt
coverage:
  checked: '2026-08-25'
  detail: Micro Connect's only API surface is the Open Platform (滴灌通开放平台) at open.microconnect.com, an enterprise console whose SPA calls an Apache ShenYu gateway at api.mcisaas.com behind a Keycloak login (realm numa-realm, client web-mcc-open-platform); there is no developer portal, no API reference and no spec at any path on any host, and the console's origin open.microconnect.cn has served an expired TLS certificate since 2024-11-27.
  evidence:
  - status: 301
    url: https://open.microconnect.com/
  - status: 200
    url: https://kc.mcisaas.com/auth/realms/numa-realm/.well-known/openid-configuration
  - status: 404
    url: https://www.microconnect.com/openapi.json
  - status: 200
    url: https://api.mcisaas.com/v3/api-docs
  - status: 404
    url: https://mcex.mo/.well-known/agent-card.json
  reason: partner-login
  state: gated
created: '2026-08-25'
description: Micro Connect (滴灌通) is a Hong Kong-founded financial market infrastructure group, established in 2021 by Charles Li (former CEO of Hong Kong Exchanges and Clearing) and Gary Zhang, that turns the daily revenue of micro, small and medium businesses into a standardised, tradable asset class. Its Daily Revenue Obligation (DRO) and revenue-based financing contracts are listed, cleared and settled on the Micro Connect (Macao) Financial Assets Exchange (MCEX) — a financial institution approved by Macao executive order Ordem Executiva n.º 47/2022 and regulated by the Monetary Authority of Macao, and wholly owned by Micro Connect Group. The group runs several operator-facing web platforms on its own SaaS stack — the Micro Connect Open Platform (open.microconnect.com) for brand and merchant data onboarding, the M-Terminal investor terminal (mt.microconnect.com), and the store/merchant consoles — all served from a single API gateway at api.mcisaas.com and authenticated by a Keycloak identity
  provider at kc.mcisaas.com. No public developer program, API reference or machine-readable API contract is published; the integration surface is reachable only after enterprise account registration and login.
image: https://www.microconnect.com/images/logo-dark.png
layout: provider
modified: '2026-08-25'
name: Micro Connect
nav: Providers
network: true
overview: 'Micro Connect is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Capital Markets, Exchange, and Revenue-Based Financing.


  Micro Connect''s developer surface includes engineering blog, support, pricing, authentication, and 14 more developer resources.'
plans:
- name: Micro Connect Plans Pricing
  plan_count: 0
  slug: micro-connect-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Micro Connect Rate Limits
  slug: micro-connect-rate-limits
scopes:
- name: Micro Connect Scopes
  scope_count: 10
  slug: micro-connect-scopes
  summary_line: 10 scopes
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 20.6
      score: 30.2
      weight: 0.15
    base: 16.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.64
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 17.6
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/micro-connect/micro-connect-2026-09-02T150543.png
security:
- kind: authentication
  name: Micro Connect Authentication
  slug: micro-connect-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Micro Connect Domain Security
  slug: micro-connect-domain-security
  summary_line: TLSv1.2 · DMARC
slug: micro-connect
tags:
- Company
- Financial Services
- Capital Markets
- Exchange
- Revenue-Based Financing
- Fintech
- Investing
- Small Business
- Hong Kong
- Macao
- China
website: https://www.microconnect.com/
---
