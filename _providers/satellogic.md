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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 6
apis:
- description: Unified Orders API in Aleph V2 that consolidates archive purchases and new-capture tasking into a single REST surface. Supports archive products, POI (point-of-interest) tasking, and AOI (area-of-inte
  name: Satellogic Aleph V2 Orders API
  slug: aleph-v2-orders-api
- description: Legacy Aleph V1 Tasking API for submitting and tracking imagery collection orders against the Satellogic NewSat constellation. Supports multiple tasking product types defined by geometry (point, polyg
  name: Satellogic Aleph V1 Tasking API
  slug: aleph-v1-tasking-api
- description: Search and order historical Satellogic imagery from the archive, including L1 Basic (L1B) multispectral products and hyperspectral products. Provides catalog discovery by AOI, date range, cloud cover,
  name: Satellogic Aleph V1 Archive API
  slug: aleph-v1-archive-api
- description: Feasibility analysis API that lets customers evaluate the likelihood and timing of a prospective tasking request — including pass opportunities, sun and look-angle constraints, and expected revisit ca
  name: Satellogic Aleph V1 Analysis API
  slug: aleph-v1-analysis-api
- description: Asset retrieval API for downloading processed imagery products and derived artifacts once a tasking or archive order is fulfilled. Provides scene listings, signed download URLs, and delivery status ac
  name: Satellogic Aleph V1 Delivery API
  slug: aleph-v1-delivery-api
- description: OAuth 2.0 Client Credentials flow used by all Aleph APIs. Customers generate API credentials inside the Aleph web platform (aleph.satellogic.com), exchange them at auth.platform.satellogic.com/oauth/t
  name: Satellogic Aleph Authentication API
  slug: aleph-authentication-api
artifact_total: 22
common:
- group: auth
  href: https://artifacts.apis.io/satellogic/security/satellogic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/satellogic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://satellogic.com
- group: start
  title: ''
  type: Portal
  url: https://developers.satellogic.com/index.html
- group: docs
  title: ''
  type: Documentation
  url: https://developers.satellogic.com/index.html
- group: docs
  title: ''
  type: Documentation
  url: https://doc.api.satellogic.com/tasking-service/description.html
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.satellogic.com/getting-started/gettingstarted.html
- group: auth
  title: ''
  type: Authentication
  url: https://developers.satellogic.com/api-authentication/getting_started.html
- group: start
  title: ''
  type: Signup
  url: https://aleph.satellogic.com/
- group: other
  title: ''
  type: Product
  url: https://satellogic.com/products/
- group: other
  title: ''
  type: Product
  url: https://satellogic.com/products/aleph-observer/
- group: other
  title: ''
  type: Product
  url: https://satellogic.com/products/multispectral-imagery/
- group: other
  title: ''
  type: Product
  url: https://satellogic.com/products/constellation-as-a-service/
- group: other
  title: ''
  type: Product
  url: https://satellogic.com/products/space-systems/
- group: other
  title: ''
  type: Company
  url: https://satellogic.com/about/
- group: company
  title: ''
  type: Newsroom
  url: https://satellogic.com/news/
- group: company
  title: ''
  type: Blog
  url: https://satellogic.com/news/press-room/
- group: operate
  title: ''
  type: PressReleases
  url: https://satellogic.com/news/press-releases/
- group: company
  title: ''
  type: InvestorRelations
  url: https://investors.satellogic.com/
- group: company
  title: ''
  type: Careers
  url: https://satellogic.com/careers/
- group: operate
  title: ''
  type: Contact
  url: https://satellogic.com/contact/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/satellogic
- group: other
  title: ''
  type: OpenSource
  url: https://github.com/satellogic/telluric
- group: other
  title: ''
  type: OpenSource
  url: https://github.com/satellogic/orbit-predictor
- group: other
  title: ''
  type: OpenSource
  url: https://github.com/satellogic/iquaflow
- group: other
  title: ''
  type: OpenSource
  url: https://github.com/satellogic/satellogic-earthview
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/satellogic/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/satellogic
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@satellogic
- group: commercial
  title: ''
  type: TermsOfService
  url: https://satellogic.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://satellogic.com/privacy-policy/
- group: other
  href: https://artifacts.apis.io/satellogic/privacy/satellogic-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/satellogic-privacy-policy.yml
created: '2026-05-24'
description: 'Satellogic is an Argentine-founded, U.S.-listed (NASDAQ: SATL) vertically integrated Earth observation company that designs, builds, and operates its own NewSat constellation to deliver sub-meter, high-frequency multispectral and hyperspectral satellite imagery. Its commercial platform Aleph unifies archive search, tasking, analysis, and delivery into a single web and API experience, available in both the legacy Aleph V1 (Tasking, Archive, Analysis, Delivery APIs) and the unified Aleph V2 Orders API. Satellogic also markets Aleph Observer for persistent daily monitoring of designated sites, Constellation-as-a-Service for priority and large-scale tasking, and Space Systems for customers who wish to purchase and operate their own Mark V class satellites. Imagery is delivered via API, FTP, and a reseller network, with OAuth 2.0 Client Credentials authentication against auth.platform.satellogic.com and product APIs under api.satellogic.com.'
features:
- Sub-meter high-resolution multispectral imagery from the NewSat constellation
- Hyperspectral imagery products for advanced spectral analysis
- Daily, high-frequency monitoring via Aleph Observer with up to 7 daily revisits
- Aleph V2 unified Orders API combining archive purchases and tasking
- Aleph V1 specialized APIs — Tasking, Archive, Analysis, Delivery
- POI (point-of-interest) and AOI (area-of-interest) tasking workflows
- Feasibility analysis API for pre-order pass and constraint evaluation
- OAuth 2.0 Client Credentials authentication via auth.platform.satellogic.com
- 24-hour access token lifetime with contract-ID-scoped requests
- Imagery delivery via API, FTP, and reseller network
- L1 Basic (L1B) and hyperspectral product tiers
- Constellation-as-a-Service for priority and large-scale tasking
- Space Systems — purchase and operate custom NewSat Mark V class satellites
- Open-source geospatial tooling (telluric, orbit-predictor, iquaflow, EarthView dataset)
- Vertically integrated — designs, builds, launches, and operates its own satellites
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/satellogic.png
layout: provider
modified: '2026-05-24'
name: Satellogic
nav: Providers
network: true
overview: 'Satellogic is listed with 6 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Earth Observation, Satellite Imagery, Geospatial, Remote Sensing, and High Resolution.


  Satellogic''s developer surface includes developer portal, documentation, getting-started guide, authentication, signup flow, engineering blog, YouTube channel, and 24 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 16.6
      score: 9.3
      weight: 0.15
    base: 15.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.82
  coverage:
    artifact_dirs: 7
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 14.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/satellogic/satellogic-2026-06-20T193438.png
security:
- kind: domain-security
  name: Satellogic Domain Security
  slug: satellogic-domain-security
  summary_line: TLSv1.2 · DMARC
slug: satellogic
tags:
- Earth Observation
- Satellite Imagery
- Geospatial
- Remote Sensing
- High Resolution
- Sub-Meter Imagery
- Multispectral
- Hyperspectral
- Tasking
- Archives
- Aleph
- New Sat
- Constellation
- Defense and Intelligence
- Energy and Mining
- Insurance
- Climate
website: https://satellogic.com
---
