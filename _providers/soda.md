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
  type: Blog
  url: https://soda-inc.jp/blog/
- group: auth
  href: https://artifacts.apis.io/soda/security/soda-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/soda-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://soda-inc.jp/
- group: company
  title: ''
  type: Website
  url: https://snkrdunk.com/
created: '2026-07-17'
description: SODA Inc. (株式会社SODA) is a Japanese consumer-technology company that operates SNKRDUNK (スニーカーダンク / スニダン), one of Japan's largest consumer-to-consumer marketplaces for sneakers, trading cards ("トレカ"), apparel, and accessories. The SNKRDUNK app lets users buy and sell collectible and secondary-market goods with professional in-house authentication (真贋鑑定 by プロ鑑定士) and a full purchase-protection / compensation guarantee, alongside a buyback service. SODA is a portfolio company of the SoftBank Vision Fund. As a consumer marketplace app, SODA publishes no public developer program or API at this time; this profile captures the company's public identity and domain-security posture for the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/soda.png
layout: provider
modified: '2026-10-06'
name: SODA
nav: Providers
network: true
overview: 'SODA is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Marketplace, E-Commerce, and Sneakers.


  SODA''s developer surface includes engineering blog and 3 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.35
  coverage:
    artifact_dirs: 5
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
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 3.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/soda/soda-2026-09-02T160050.png
security:
- kind: domain-security
  name: SODA Domain Security
  slug: soda-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: soda
tags:
- Company
- Consumer
- Marketplace
- E-Commerce
- Sneakers
- Trading Cards
- Resale
- Japan
- Authentication
website: https://soda-inc.jp/
---
