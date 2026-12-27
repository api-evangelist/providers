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
api_count: 1
apis:
- description: Merchant-facing Open Platform exposing gateway-style APIs for goods, orders, logistics, promotions, and store management.
  name: Pinduoduo Open Platform
  slug: pinduoduo-open-platform
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/pinduoduo/hosts/pinduoduo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pinduoduo-hosts.yml
- group: build
  href: https://artifacts.apis.io/pinduoduo/packages/pinduoduo-packages.yml
  title: ''
  type: SDKs
  url: packages/pinduoduo-packages.yml
- group: build
  href: https://artifacts.apis.io/pinduoduo/packages/pinduoduo-packages.yml
  title: ''
  type: Packages
  url: packages/pinduoduo-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pinduoduo
- group: auth
  href: https://artifacts.apis.io/pinduoduo/security/pinduoduo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pinduoduo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pinduoduo.com
- group: docs
  title: ''
  type: Documentation
  url: https://open.pinduoduo.com/docs
coverage:
  checked: '2026-12-10'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found despite probing documented Open Platform pages.
  evidence:
  - status: 403
    url: https://api.pinduoduo.com/openapi.json
  - status: 403
    url: https://api.pinduoduo.com/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-17'
description: 'Pinduoduo is a China-focused social commerce and agriculture-first e-commerce marketplace operated by PDD Holdings (Nasdaq: PDD), the multinational commerce group that also runs the cross-border marketplace Temu. Pinduoduo pioneered the "team purchase" (group-buy) model, connecting hundreds of millions of consumers directly with farmers, manufacturers, and merchants at scale. For developers, Pinduoduo runs a merchant-facing Open Platform (open.pinduoduo.com) that exposes gateway-style APIs for goods, orders, logistics, promotions, and store management to ISVs and merchant tools; that platform is geo-restricted to mainland China and was not directly reachable for artifact capture in this pass. This profile was surfaced as a portfolio company of Hongshan (formerly Sequoia Capital China) and enriched with verifiable corporate identity and domain security posture.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pinduoduo.png
layout: provider
modified: '2026-07-20'
name: Pinduoduo
nav: Providers
network: true
overview: 'Pinduoduo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Technology, E-Commerce, Marketplace, and Retail.


  Pinduoduo''s developer surface includes documentation and 6 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 6.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.85
      facet: regulatory
      mean: 15.1
      score: 2.8
      weight: 0.15
    base: 8.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.86
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 6.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pinduoduo/pinduoduo-2026-09-02T151256.png
security:
- kind: domain-security
  name: Pinduoduo Domain Security
  slug: pinduoduo-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pinduoduo
tags:
- Company
- Technology
- E-Commerce
- Marketplace
- Retail
- Social Commerce
- China
website: https://pinduoduo.com
---
