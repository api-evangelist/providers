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
  url: https://affiliate.fantasyakhada.com/blog/
- group: auth
  href: https://artifacts.apis.io/fantasy-akhada/security/fantasy-akhada-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fantasy-akhada-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://affiliate.fantasyakhada.com/
- group: other
  title: ''
  type: ParentCompany
  url: https://www.supersixsports.com/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/FantasyAkhada
- group: company
  title: ''
  type: LinkedIn
  url: https://in.linkedin.com/company/fantasyakhada
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/FantasyAkhada/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/fantasyakhada/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCtkKN933dPJN9dA74U3KC_w
coverage:
  checked: '2026-08-12'
  detail: Fantasy Akhada shipped only a consumer fantasy-sports app (iOS, sideloaded Android APK, React web lobby) and never published a developer portal, API, SDK or webhook surface - and its canonical host www.fantasyakhada.com no longer resolves at all, being a dangling CNAME to a deleted AWS ap-south-1 load balancer, with every backend service host named in the company's own JavaScript bundles likewise withdrawn from DNS.
  evidence:
  - note: DNS NXDOMAIN - CNAME to dualstack.supersix-alb-76454354.ap-south-1.elb.amazonaws.com, which is itself NXDOMAIN (deleted load balancer)
    status: 0
    url: https://www.fantasyakhada.com/
  - note: DNS NXDOMAIN
    status: 0
    url: https://api.fantasyakhada.com/
  - note: soft 200 - returns the site's 23,915-byte marketing HTML catch-all, not a document
    status: 200
    url: https://affiliate.fantasyakhada.com/.well-known/security.txt
  - note: soft 200 - returns the SPA's 6,110-byte HTML shell, not a spec
    status: 200
    url: https://app.fantasyakhada.com/openapi.json
  - note: soft 200 - HTML shell, rejected as an agent card; nothing written to a2a/
    status: 200
    url: https://app.fantasyakhada.com/.well-known/agent-card.json
  - status: 404
    url: https://play.google.com/store/apps/details?id=com.fantasyakhada.akhada
  - status: 404
    url: https://apps.apple.com/in/app/fantasy-akhada/id1555409649
  reason: no-developer-program
  state: none
created: '2026-08-12'
description: 'Fantasy Akhada is an Indian daily-fantasy-sports platform operated by Super Six Sports Gaming Private Limited (CIN U72900HR2019PTC083570) of Gurugram, Haryana, founded in 2020 by Amit Purohit, Sumit Kumar Jha, Sahil Ahuja, Amit Bhardwaj and Ankit Upreti, with cricket commentator Harsha Bhogle as brand ambassador. Users build virtual teams for real cricket, football, kabaddi, basketball and hockey fixtures and enter free and cash contests, with the platform taking a commission on entry fees; it marketed itself on the lowest commission rates in the category and claimed 3.5 to 4 million registered users. The product shipped only as a consumer iOS app and a sideloaded Android APK plus a React single-page web lobby - there is no developer program, public API, SDK, webhook surface or developer portal of any kind, and none has ever been published. As of the August 2026 probe the brand''s own web presence is broken: www.fantasyakhada.com is a dangling CNAME to a deleted AWS ap-south-1
  load balancer, the apex carries no address record, every backend service host referenced by the company''s own JavaScript bundles has been withdrawn from DNS, and only stale static CloudFront/S3 builds remain. India''s Promotion and Regulation of Online Gaming Act 2025 banned real-money online games nationwide in August 2025.'
layout: provider
modified: '2026-10-06'
name: Fantasy Akhada
nav: Providers
network: true
overview: 'Fantasy Akhada is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fantasy Sports, Sports, Online Gaming, and Consumer Mobile.


  Fantasy Akhada''s developer surface includes engineering blog, YouTube channel, and 7 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 4.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.82
  coverage:
    artifact_dirs: 5
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 44.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 2.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fantasy-akhada/fantasy-akhada-2026-09-02T145503.png
security:
- kind: domain-security
  name: Fantasy Akhada Domain Security
  slug: fantasy-akhada-domain-security
  summary_line: TLSv1.3 · DMARC
slug: fantasy-akhada
tags:
- Company
- Fantasy Sports
- Sports
- Online Gaming
- Consumer Mobile
- Cricket
- India
- Entertainment
website: https://affiliate.fantasyakhada.com/
---
