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
  url: https://cutt.com
- group: auth
  href: https://artifacts.apis.io/cutt/security/cutt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cutt-domain-security.yml
created: '2026-07-17'
description: 'cutt (cutt.com) is a Chinese technology company surfaced from the published portfolio of Qiming Venture Partners and added to the API Evangelist network as an enrichment lead. As of the 2026-07-20 enrichment pass the company has no reachable public web presence: the cutt.com apex does not complete an HTTPS connection, www.cutt.com returns HTTP 404 for the site root and every probed path, and no developer, documentation, or API subdomain (api./developer./docs./ dev./open.) resolves. One surviving subdomain, zhiyue.cutt.com, issues a 301 redirect to api.zhiyueapp.cn — a live JSON API host fronted by an APISIX 3.4.1 gateway that returns an empty 200 body and publishes no documentation. The zhiyueapp.cn domain is registered to 北京简网生活圈科技有限公司 (Beijing Jianwang Life Circle Technology Co., Ltd.), which appears to be the operating entity behind the cutt.com property. The cutt.com domain itself was created in 2003 and remains registered through Alibaba Cloud Computing Ltd. (HiChina)
  with an April 2027 expiry, so the registration is maintained even though the public site is not being served. No OpenAPI, AsyncAPI, SDK, portal, changelog, status page, or /.well-known/ discovery document could be found on any reachable host. This profile therefore records probed infrastructure evidence only; it carries no fabricated API surface and should be revisited if the company restores a public developer presence.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cutt.png
layout: provider
modified: '2026-07-20'
name: cutt
nav: Providers
network: true
overview: cutt is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Qiming Portfolio, China, Unverified API Surface, and Dormant.
random_paper: 8
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 15.1
      score: 1.4
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.77
  coverage:
    artifact_dirs: 3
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 2.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: cutt Domain Security
  slug: cutt-domain-security
  summary_line: no transport/DNS hardening detected
slug: cutt
tags:
- Company
- Qiming Portfolio
- China
- Unverified API Surface
- Dormant
website: https://cutt.com
---
