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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/tamara-mellon/well-known/tamara-mellon-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tamara-mellon-well-known.yml
- group: design
  href: https://artifacts.apis.io/tamara-mellon/conformance/tamara-mellon-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tamara-mellon-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tamara-mellon/llms/tamara-mellon-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tamara-mellon-llms.txt
- group: auth
  href: https://artifacts.apis.io/tamara-mellon/security/tamara-mellon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tamara-mellon-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shop.tamaramellon.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TamaraMellon
- group: other
  title: ''
  type: SecondaryMarketListing
  url: https://forgeglobal.com/tamara-mellon_stock/
coverage:
  checked: '2026-08-29'
  detail: 'Tamara Mellon is a direct-to-consumer luxury footwear retailer with no developer program, and its web presence is currently dark: www.tamaramellon.com returns a bare HTTP 404 on every path from an unprovisioned CDN origin whose TLS certificate does not cover the domain, while the brand''s Shopify storefront at shop.tamaramellon.com 302s to a store password gate, so the only machine-readable documents on any host it controls are Shopify''s own Customer Account OIDC/OAuth metadata.'
  evidence:
  - status: 404
    url: https://www.tamaramellon.com/
  - status: 404
    url: https://www.tamaramellon.com/.well-known/api-catalog
  - status: 302
    url: https://shop.tamaramellon.com/
  - status: 401
    url: https://shop.tamaramellon.com/products.json
  - status: 404
    url: https://www.tamaramellon.com/api/ucp/mcp
  - status: 200
    url: https://shop.tamaramellon.com/.well-known/openid-configuration
  - status: 200
    url: https://github.com/TamaraMellon
  reason: not-a-software-company
  state: none
created: '2026-08-29'
description: 'Tamara Mellon Brand, Inc. is a Los Angeles based direct-to-consumer luxury footwear company founded in 2016 by designer Tamara Mellon, co-founder of Jimmy Choo, together with chief executive Jill Layfield. The brand sells Italian-made women''s shoes and accessories straight to customers online rather than through wholesale, releasing product in monthly drops instead of following the traditional fashion calendar, and it is reported to have raised roughly $87 million in venture funding after the earlier Tamara Mellon LLC filed for Chapter 11 in 2015. In August 2025 the company announced a licensing and operating partnership with footwear licensing firm Titan Industries. It is a consumer goods retailer rather than a software company: it publishes no public API, developer portal, SDK, or machine-readable specification of any kind. As probed on 2026-08-29 its canonical domain returns HTTP 404 on every path from an unprovisioned CDN origin, and its Shopify storefront at shop.tamaramellon.com
  redirects to a store password gate.'
image: https://avatars.githubusercontent.com/u/25162387?v=4
layout: provider
modified: '2026-08-29'
name: Tamara Mellon
nav: Providers
network: true
overview: Tamara Mellon is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fashion, Footwear, Luxury, and Retail.
random_paper: 2
scopes:
- name: Tamara Mellon Scopes
  scope_count: 4
  slug: tamara-mellon-scopes
  summary_line: 4 scopes
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    base: 8.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.34
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 9.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tamara-mellon/tamara-mellon-2026-09-02T162509.png
security:
- kind: authentication
  name: Tamara Mellon Authentication
  slug: tamara-mellon-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Tamara Mellon Domain Security
  slug: tamara-mellon-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tamara-mellon
tags:
- Company
- Fashion
- Footwear
- Luxury
- Retail
- Direct to Consumer
- E-Commerce
- Consumer Goods
- Apparel
website: https://shop.tamaramellon.com/
---
