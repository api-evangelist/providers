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
- group: company
  title: ''
  type: Website
  url: https://huckberry.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Huckberry
- group: operate
  title: ''
  type: Support
  url: https://help.huckberry.com/hc/en-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://huckberry.com/terms
- group: auth
  href: https://artifacts.apis.io/huckberry/security/huckberry-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/huckberry-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/huckberry/llms/huckberry-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/huckberry-llms.txt
coverage:
  checked: '2026-08-22'
  detail: 'Huckberry is a direct-to-consumer retailer with no developer program: api., developer., developers., partners., status. and mcp.huckberry.com do not resolve in DNS, its public GitHub organization (Huckberry Inc) is eight repositories of which seven are forks of third-party Ruby e-commerce gems, affiliate integration is outsourced to Partnerize, and the only anonymously readable machine surface on any Huckberry host is Zendesk''s own Help Center API on the help.huckberry.com tenant; huckberry.com itself answers every path — /llms.txt, /openapi.json, /graphql, /api/mcp and all /.well-known/* — with an identical HTTP 403 Cloudflare managed challenge, so absence on that host is unconfirmed rather than measured.'
  evidence:
  - status: 403
    url: https://huckberry.com/.well-known/agent-card.json
  - status: 403
    url: https://huckberry.com/openapi.json
  - status: 404
    url: https://help.huckberry.com/.well-known/api-catalog
  - status: 200
    url: https://help.huckberry.com/api/v2/help_center/en-us/articles.json
  - status: 200
    url: https://api.github.com/orgs/Huckberry
  reason: no-developer-program
  state: none
created: '2026-08-22'
description: 'Huckberry is an American direct-to-consumer online retailer of men''s apparel, outdoor gear and lifestyle goods, founded in 2010 by Andy Forch and Richard Greiner and headquartered in San Francisco with offices in Austin and Columbus. It pairs a first-party e-commerce storefront with a large editorial operation — the Huckberry Journal — and an in-house brand portfolio, selling an "everyday adventure" assortment that sits between traditional outdoor retail and menswear. Huckberry is a retailer, not a software vendor: it publishes no developer program, no public API, no SDK and no machine-readable contract. Its public GitHub organization (Huckberry Inc) holds eight repositories, seven of them forks of third-party Ruby e-commerce gems — Solidus AvaTax, Affirm, Paperclip, omniauth-slack — which evidence a self-hosted Ruby storefront rather than a published platform. Partner and affiliate integration is outsourced to the Partnerize network, and customer self-service runs on a Zendesk
  help center tenant at help.huckberry.com.'
layout: provider
modified: '2026-08-22'
name: Huckberry
nav: Providers
network: true
overview: 'Huckberry is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Retail, Direct to Consumer, and Apparel.


  Huckberry''s developer surface includes support and 5 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 7.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.18
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 44.6
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 6.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/huckberry/huckberry-2026-09-02T145800.png
security:
- kind: domain-security
  name: Huckberry Domain Security
  slug: huckberry-domain-security
  summary_line: TLSv1.3 · DMARC
slug: huckberry
tags:
- Company
- E-Commerce
- Retail
- Direct to Consumer
- Apparel
- Outdoor
- Consumer Goods
- Media
website: https://huckberry.com/
---
