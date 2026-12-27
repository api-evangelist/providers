---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Wangdiantong (旺店通) ERP Open Platform HTTP API (openapi2). Endpoints are named PHP methods (e.g. trade_push.php, trade_query.php, goods_push.php, stock_query.php) grouped into basics (shops/warehou
  name: Wangdiantong Open Platform API
  slug: wangdiantong-open-platform-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Blog
  url: https://www.wangdian.cn/news/
- group: company
  title: ''
  type: Website
  url: https://www.wangdian.cn/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://open.wangdian.cn/
- group: docs
  title: ''
  type: Documentation
  url: https://open.wangdian.cn/open/guide?path=guide_kfzn
- group: docs
  title: ''
  type: APIReference
  url: https://open.wangdian.cn/qyb/open/apidoc
- group: operate
  title: ''
  type: Support
  url: https://open.wangdian.cn/open/support
- group: auth
  href: https://artifacts.apis.io/huice/authentication/huice-authentication.yml
  title: ''
  type: Authentication
  url: authentication/huice-authentication.yml
- group: design
  href: https://artifacts.apis.io/huice/conventions/huice-conventions.yml
  title: ''
  type: Conventions
  url: conventions/huice-conventions.yml
- group: start
  href: https://artifacts.apis.io/huice/sandbox/huice-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/huice-sandbox.yml
- group: design
  href: https://artifacts.apis.io/huice/errors/huice-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/huice-error-codes.yml
- group: design
  href: https://artifacts.apis.io/huice/lifecycle/huice-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/huice-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/huice/well-known/huice-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/huice-well-known.yml
- group: agent
  href: https://artifacts.apis.io/huice/llms/huice-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/huice-llms.txt
- group: auth
  href: https://artifacts.apis.io/huice/security/huice-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/huice-domain-security.yml
created: '2026-07-17'
description: Huice (慧策) is a Chinese enterprise software company whose flagship product, Wangdiantong (旺店通) ERP, is a tailor-made e-commerce management system for merchants operating across multiple online channels. It provides order management, warehouse and inventory management (WMS), goods and product-archive management, procurement, after-sales/returns processing, and financial operations (慧经营). Huice runs a public Open Platform (open.wangdian.cn) exposing an HTTP API (openapi2) for third-party integrators to synchronize shops, goods, orders, stock, purchasing, and logistics. The API uses a sid + appkey + timestamp + MD5 signature (sign) authentication scheme, page_no/page_size pagination, and a code/message response envelope, with separate sandbox and production hosts.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/huice.png
layout: provider
modified: '2026-10-06'
name: Huice
nav: Providers
network: true
overview: 'Huice is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, E-Commerce, ERP, and Order Management.


  Huice''s developer surface includes engineering blog, documentation, API reference, support, authentication, sandbox, and 8 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 17.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.47
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 16.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/huice/huice-2026-07-25T221632.png
security:
- kind: authentication
  name: Huice Authentication
  slug: huice-authentication
  summary_line: signature · 1 scheme
- kind: domain-security
  name: Huice Domain Security
  slug: huice-domain-security
  summary_line: TLSv1.3 · DMARC
slug: huice
tags:
- Company
- Enterprise
- E-Commerce
- ERP
- Order Management
- Inventory
- Warehouse Management
- Retail
- Software-as-a-Service
- China
website: https://www.wangdian.cn/
---
