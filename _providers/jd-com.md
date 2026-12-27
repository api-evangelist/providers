---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 17
apis:
- description: JOS authorization is JD's OAuth 2.0 flow for shop owners and JD enterprise accounts to grant a partner ISV application access. The platform issues an access token and refresh token scoped per shop / p
  name: JD Open Platform (JOS) OAuth Authorization
  slug: jos-authorization
- description: The ware (商品) API group covers product creation, modification, deletion, and querying; SKU management, inventory, price adjustments, product attributes, and category management for JD POP merchants.
  name: JD Open Platform Ware (Product) API
  slug: jos-ware
- description: The order (订单) API group lets ERP / OMS vendors retrieve JD orders, order details, customer information, and order logistics events; update order status; cancel and split orders; and pull order financ
  name: JD Open Platform Order API
  slug: jos-order
- description: 'The promotion (促销) API group manages JD shop-level promotions: full reduction, coupons, gift promotions, and time-limited deals — including create / read / update / cancel operations.'
  name: JD Open Platform Promotion API
  slug: jos-promotion
- description: The after-sale (售后) API group handles return, refund, exchange, and complaint workflows initiated by JD buyers, including approval / rejection actions and reverse- logistics coordination.
  name: JD Open Platform After-Sale (Service) API
  slug: jos-after-sale
- description: Inventory and warehouse APIs let merchants synchronize stock levels per warehouse, manage reserved inventory, and reconcile with JD's FBP (Fulfilled by POP) and SOP (Sold on POP) fulfillment modes.
  name: JD Open Platform Warehouse / Inventory API
  slug: jos-warehouse
- description: Finance (财务) APIs return JD seller bills, payout records, invoice information, and reconciliation reports for merchants and their ERP systems.
  name: JD Open Platform Finance API
  slug: jos-finance
- description: Shop (店铺) APIs expose shop information, shop configuration, shop categories, and shop decoration metadata for JD POP merchants.
  name: JD Open Platform Shop API
  slug: jos-shop
- description: Customer service (客服) APIs integrate with JD's IM and service workflows — letting merchants pull customer inquiries, route to internal agents, and post agent responses through JD's messaging channel.
  name: JD Open Platform Customer Service API
  slug: jos-customer
- description: The JOS Message Channel pushes near-real-time events for orders, products, after-sale, inventory, and finance to partner-registered endpoints. Partners ack each event and verify the JD signature.
  name: JD Open Platform JOS Message Channel
  slug: jos-jdmessage
- description: The JD Logistics API (JD Quick Pass / JDL) lets merchants and 3PL partners create logistics orders against JD's nationwide network — including waybill generation, pickup booking, and end-to-end tracki
  name: JD Logistics API
  slug: jos-logistics
- description: The FBP (Fulfilled by POP) API lets merchants register stock into JD's warehouses, generate inbound waybills, and inspect inbound and outbound movements that JD fulfills on the merchant's behalf.
  name: JD FBP / 入仓 Fulfillment API
  slug: jos-fbp
- description: JD Cloud Compute APIs manage Cloud Virtual Machines (CVM), lightweight VMs, GPU instances, bare metal servers, and Function Compute — covering create / scale / snapshot / image lifecycle.
  name: JD Cloud Compute (VM) API
  slug: compute
- description: JD Cloud Object Storage is an S3-compatible object store for unstructured data, with bucket / object lifecycle, versioning, lifecycle, and CDN-origin support.
  name: JD Cloud Object Storage Service (OSS) API
  slug: object-storage
- description: JD Cloud CDN exposes content delivery configuration, cache rule management, purge / prefetch, and usage reporting across JD's global edge network.
  name: JD Cloud CDN API
  slug: cdn
- description: JD Cloud database APIs provision and manage relational databases (MySQL, SQL Server, PostgreSQL, MariaDB), distributed SQL (StarDB, TiDB), and NoSQL services (MongoDB, Redis, Memcached).
  name: JD Cloud Database (RDS) APIs
  slug: rds
- description: JD Cloud AI Platform exposes OCR (general, ID card, bank card, business license), speech (STT, TTS), computer vision, and the JoyBuilder model development platform.
  name: JD Cloud OCR / AI APIs
  slug: ai-ocr
artifact_total: 21
common:
- group: other
  href: https://artifacts.apis.io/jd-com/hosts/jd-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jd-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/jd-com/integrations/jd-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/jd-com-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/jd-com/plans/jd-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jd-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/jd-com/rate-limits/jd-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/jd-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/jd-com/finops/jd-com-finops.yml
  title: ''
  type: FinOps
  url: finops/jd-com-finops.yml
- group: company
  title: ''
  type: Website
  url: https://jd.com
- group: auth
  href: https://artifacts.apis.io/jd-com/security/jd-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jd-com-domain-security.yml
- group: other
  title: ''
  type: Marketplace
  url: https://www.jd.com/
- group: other
  title: ''
  type: JDWorldwide
  url: https://www.jd.id/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://open.jd.com/
- group: docs
  title: ''
  type: Documentation
  url: https://open.jd.com/home/home#/doc/common
- group: docs
  title: ''
  type: APIReference
  url: https://open.jd.com/home/home#/doc/api
- group: other
  title: ''
  type: JDCloud
  url: https://www.jdcloud.com/en/
- group: docs
  title: ''
  type: JDCloudDocs
  url: https://docs.jdcloud.com/cn/
- group: other
  title: ''
  type: JDLogistics
  url: https://www.jdl.com/
- group: other
  title: ''
  type: JDHealth
  url: https://www.jdhealth.com/
- group: other
  title: ''
  type: ParentCompany
  url: https://corporate.jd.com/
- group: company
  title: ''
  type: InvestorRelations
  url: https://ir.jd.com/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/jd-opensource
- group: company
  title: ''
  type: TechBlog
  url: https://tech.jd.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/jd.com/
coverage:
  checked: '2026-12-09'
  detail: Provider's main site and developer portal return JavaScript shells with no machine-readable specs.
  evidence:
  - status: 200
    url: https://open.jd.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-23'
description: 'JD.com (Jingdong) is one of China''s largest direct-sales e-commerce platforms, operating a vast first-party retail business and a third-party (POP) marketplace alongside JD Logistics (one of China''s largest integrated logistics networks), JD Health, JD Industrials, JD Property, and JD Cloud. JD exposes two distinct developer platforms: JD Open Platform (open.jd.com) — also known as JOS (Jingdong Open Service) — which hosts the partner / ISV REST API for sellers and ERP / OMS vendors covering ware (product), order, promotion, after-sale, warehouse, finance, customer service, message, JD logistics, and B2B; and JD Cloud (jdcloud.com) — JD''s public cloud with compute (Cloud Virtual Machine, GPU, bare metal, function compute), storage (object, block, file), network (VPC, CDN, load balancer), database (MySQL, TiDB, StarDB, Redis, MongoDB, ClickHouse), AI (JoyBuilder, JoyAgent, JoyCode, OCR, speech), and security services.'
finops:
- has_sources: false
  method: generated
  name: JD.com (Jingdong) Finops
  primary_unit: ''
  service_category: API
  slug: jd-com-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/jd-com.png
layout: provider
modified: '2026-09-16'
name: JD.com (Jingdong)
nav: Providers
network: true
overview: 'JD.com (Jingdong) is listed with 17 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include E-Commerce, Marketplace, China, Cloud Platform, and Logistics.


  JD.com (Jingdong)''s developer surface includes documentation, API reference, GitHub presence, and 18 more developer resources.'
plans:
- name: JD.com (Jingdong) Plans Pricing
  plan_count: 1
  slug: jd-com-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 2
  name: JD.com (Jingdong) Rate Limits
  slug: jd-com-rate-limits
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 11.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.16
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 0.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 71.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 9.2
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/jd-com/jd-com-2026-06-20T183726.png
security:
- kind: domain-security
  name: JD.com (Jingdong) Domain Security
  slug: jd-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: jd-com
tags:
- E-Commerce
- Marketplace
- China
- Cloud Platform
- Logistics
- Retail
- JD Open Platform
- JD Cloud
- JOS
website: https://jd.com
---
