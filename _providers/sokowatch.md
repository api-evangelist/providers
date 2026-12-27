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
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://wasoko.com/press/
- group: auth
  href: https://artifacts.apis.io/sokowatch/security/sokowatch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sokowatch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wasoko.com
- group: other
  title: ''
  type: MergedEntity
  url: https://maxabwasoko.com
- group: other
  title: ''
  type: MaxAB
  url: https://maxab.io
- group: other
  title: ''
  type: LegacyBrand
  url: https://sokowatch.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wasokoglobal
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/wasokoglobal
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/WasokoOfficial
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/wasokoofficial
- group: other
  title: ''
  type: GooglePlay
  url: https://play.google.com/store/apps/details?id=com.sokowatch.duka
- group: other
  title: ''
  type: AppStore
  url: https://apps.apple.com/app/wasoko/id1502076383
- group: build
  title: ''
  type: GitHub
  url: https://github.com/Sokowatch
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/sokowatch
- group: company
  title: ''
  type: Careers
  url: https://wasoko.com/careers
created: '2026-05-24'
description: 'Sokowatch — rebranded as Wasoko in 2022 — is a pan-African B2B e-commerce and distribution platform serving informal retailers (the mom-and-pop dukas, kiosks, and neighborhood shops that move the majority of fast-moving consumer goods across the continent). Founded in 2016 in Nairobi, Kenya by Daniel Yu, the platform lets small shopkeepers order FMCG inventory via a mobile app or SMS, with free same-day delivery to the shop door, eliminating costly trips to wholesalers. Wasoko layers embedded fintech on top of commerce: buy-now-pay-later inventory credit, working-capital loans for shopkeepers who often lack access to traditional banking, and digital payments. At peak the company operated across Kenya, Tanzania, Uganda, Rwanda, Côte d''Ivoire, Senegal, and the Democratic Republic of the Congo. In December 2023, Wasoko announced a merger with Egyptian B2B peer MaxAB, which closed in August 2024 to form MaxAB-Wasoko, Africa''s largest B2B informal-retail network with more than
  450,000 merchants across eight countries (combining MaxAB''s North African footprint in Egypt and Morocco with Wasoko''s Sub-Saharan reach) and roughly 4,000 employees, co-led by Daniel Yu and MaxAB founder Belal El-Megharbel. Post-merger the group exited underperforming markets (Zambia, Uganda, Senegal) and pivoted harder into fintech, where margins exceed core distribution. Wasoko''s revenue model is wholesale-to-retail product sales plus fintech (credit, payments) and logistics fees. The platform is operated as a closed retailer-facing app; there is no public developer API, SDK, partner integration program, or open-source release for the commerce, logistics, or fintech surface. The legacy Sokowatch GitHub organization exists but contains only forks of third-party tools (Apache Superset, Fineract CN, Botpress, Kutt, Portainer) used internally, with no first-party libraries or specifications.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sokowatch.png
layout: provider
modified: '2026-10-06'
name: Sokowatch / Wasoko
nav: Providers
network: true
overview: 'Sokowatch / Wasoko is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include B2B Commerce, Informal Retail, Distribution, Supply Chain, and Last Mile Delivery.


  Sokowatch / Wasoko''s developer surface includes engineering blog, GitHub presence, and 13 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 4.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.97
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
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - egypt
    - kenya
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
    - mena
    - north-africa
  previous_composite: 4.0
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
screenshot: https://apis.io/screenshots/sokowatch/sokowatch-2026-06-20T194142.png
security:
- kind: domain-security
  name: Sokowatch / Wasoko Domain Security
  slug: sokowatch-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: sokowatch
tags:
- B2B Commerce
- Informal Retail
- Distribution
- Supply Chain
- Last Mile Delivery
- Consumer Packaged Goods
- Embedded Fintech
- Inventory Credit
- Buy Now Pay Later
- Working Capital
- Mobile Commerce
- Africa
- East Africa
- Kenya
- Egypt
- Financial Inclusion
website: https://wasoko.com
---
