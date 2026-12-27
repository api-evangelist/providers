---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
api_count: 1
apis:
- description: TG3D Studio's two RESTful API libraries. ScanAPI (free to partners) controls the Scanatic 360 Body Scanner and registers Cloudzet scan users; APIConnect manipulates data across the Scanatic Body, Nuno
  name: Scanatic APIs (ScanAPI + APIConnect)
  slug: scanatic-apis-scanapi-apiconnect
artifact_total: 4
common:
- group: company
  title: ''
  type: Blog
  url: https://tg3ds.com/tg3d-blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://tg3ds.com/feed/
- group: auth
  href: https://artifacts.apis.io/tg3d-studio/security/tg3d-studio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tg3d-studio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tg3ds.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://tg3ds.zendesk.com/hc/en-us/categories/900001218663-Business-Integration-with-APIs
- group: docs
  title: ''
  type: Documentation
  url: https://tg3ds.zendesk.com/hc/en-us
- group: docs
  title: ''
  type: APIReference
  url: https://tg3ds.zendesk.com/hc/en-us/categories/900001218663-Business-Integration-with-APIs
- group: operate
  title: ''
  type: Support
  url: https://tg3ds.zendesk.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://strikingly.tg3ds.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tg3ds.com/scanatic-studio-pricing
- group: start
  title: ''
  type: Login
  url: https://api.tg3ds.com/mtm
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mtm.tg3ds.com/mtm/activation/legal
- group: auth
  href: https://artifacts.apis.io/tg3d-studio/authentication/tg3d-studio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tg3d-studio-authentication.yml
- group: design
  href: https://artifacts.apis.io/tg3d-studio/conventions/tg3d-studio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tg3d-studio-conventions.yml
- group: agent
  href: https://artifacts.apis.io/tg3d-studio/well-known/tg3d-studio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tg3d-studio-well-known.yml
- group: agent
  href: https://artifacts.apis.io/tg3d-studio/llms/tg3d-studio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tg3d-studio-llms.txt
- group: commercial
  href: https://artifacts.apis.io/tg3d-studio/plans/tg3d-studio-plans.yml
  title: ''
  type: Plans
  url: plans/tg3d-studio-plans.yml
- group: commercial
  href: https://artifacts.apis.io/tg3d-studio/terms/tg3d-studio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tg3d-studio-terms-of-service.yml
created: '2026-07-17'
description: 'TG3D Studio Inc. is a 3D fashion technology company (founded 2016, headquartered in Taiwan) whose Scanatic platform digitizes the body, materials, and clothing for made-to-measure and custom fashion. Its products include the Scanatic 360 Body Scanner (roughly 250 body measurements captured in seconds), Scanatic Studio 3D product-visualization and digital-sampling software, the Cloudzet mobile body-scan app, and the BESPOKE-N virtual try-on app. For developers and partners, TG3D exposes two RESTful API libraries: ScanAPI — offered free to partners for integrating Cloudzet scan-user registration and building custom UI that controls the Scanatic 360 Body Scanner — and APIConnect, which manipulates data across the Scanatic Body, Nuno3D, and StyleBook services. API access is key-based and issued from the Scanatic for Fashion Developer Console; all HTTPS traffic is 256-bit encrypted and each Scanatic Body Service includes up to 1,500 free API requests per month.'
image: https://tg3ds.com/
layout: provider
modified: '2026-10-06'
name: TG3D Studio
nav: Providers
network: true
overview: 'TG3D Studio is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, 3D Body Scanning, Fashion Technology, Made-to-Measure, and Digital Fashion.


  TG3D Studio''s developer surface includes engineering blog, documentation, API reference, support, pricing, authentication, and 12 more developer resources.'
plans:
- name: TG3D Studio Plans
  plan_count: 4
  slug: tg3d-studio-plans
random_paper: 39
score:
  band: thin
  composite: 26.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.7
      facet: regulatory
      mean: 15.1
      score: 10.4
      weight: 0.15
    base: 27.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.94
  coverage:
    artifact_dirs: 12
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - taiwan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 26.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tg3d-studio/tg3d-studio-2026-09-02T163310.png
security:
- kind: authentication
  name: TG3D Studio Authentication
  slug: tg3d-studio-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: TG3D Studio Domain Security
  slug: tg3d-studio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tg3d-studio
tags:
- Company
- 3D Body Scanning
- Fashion Technology
- Made-to-Measure
- Digital Fashion
- Body Measurement
- Apparel
website: https://tg3ds.com
---
