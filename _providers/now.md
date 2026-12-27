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
- description: Punchout / roundtrip integration that connects a customer's ERP or third-party procurement system to shop.dnow.com using cXML or OCI. DNOW configures the connection so buyers can browse the DNOW catal
  name: DigitalNOW ERP Punchout (cXML / OCI)
  slug: digitalnow-erp-punchout
artifact_total: 19
common:
- group: company
  title: ''
  type: Blog
  url: https://www.dnow.com/news
- group: company
  title: ''
  type: BlogRSS
  url: https://www.dnow.com/news/rss.xml
- group: auth
  href: https://artifacts.apis.io/now/security/now-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/now-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dnow.com
- group: start
  title: ''
  type: Portal
  url: https://shop.dnow.com/
- group: other
  title: ''
  type: Overview
  url: https://www.dnow.com/digital-solutions
- group: other
  title: ''
  type: Company
  url: https://www.dnow.com/company
- group: company
  title: ''
  type: InvestorRelations
  url: https://ir.dnow.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dnowinc
- group: other
  title: ''
  type: StockTicker
  url: https://www.nyse.com/quote/XNYS:DNOW
- group: other
  title: ''
  type: Absences
  url: ''
- group: other
  title: ''
  type: ProductPage
  url: https://www.dnow.com/ecommerce
created: '2026-05-23'
description: 'DNOW Inc. (NYSE: DNOW), formerly NOW Inc. and operating as DistributionNOW, is a Houston-headquartered Fortune 1000 distributor of pipe, valves, fittings (PVF), pumps and packaged, engineered process and production equipment serving the upstream, midstream, downstream energy, and industrial sectors. Spun off from National Oilwell Varco in 2014 and built on a heritage that spans more than 160 years, DNOW combines a global network of distribution branches and engineering facilities with the DigitalNOW platform — shop.dnow.com B2B eCommerce, cXML/OCI ERP punchout integrations, the eSpec product configurator, the AccessNOW automated inventory control system, and a library of customer-facing mobile applications. DNOW does not publish a public developer portal, OpenAPI specifications, or a self-serve API program; customer integrations are delivered through configured cXML/OCI punchout sessions tied to enterprise ERP systems. In June 2025 DNOW announced a definitive merger agreement
  to acquire MRC Global in an all-stock transaction valued at approximately $1.5 billion.'
features:
- description: Distributor of pipe, valves, fittings (PVF), pumps and packaged, engineered process and production equipment to upstream, midstream, downstream energy, and industrial customers worldwide.
  name: Energy and Industrial Distribution
- description: Umbrella platform spanning shop.dnow.com B2B eCommerce, cXML/OCI ERP punchout, the eSpec configurator, AccessNOW automated inventory control, and a library of customer mobile applications, marketed as using AI, machine learning, mobile, and IoT.
  name: DigitalNOW Platform
- description: Online eCatalog covering more than 160,000 SKUs with real-time, account-specific contract pricing, approvals, and invoicing; broader inventory referenced as 300,000 stocked SKUs across the company.
  name: shop.dnow.com Catalog Scale
- description: Customer ERP and third-party procurement systems integrate to shop.dnow.com via cXML or OCI punchout / roundtrip with automated PO creation, approval, invoice generation, and shipment notifications.
  name: ERP Punchout Integration
- description: 24/7 secured tool-crib and stockroom access via badge, keypad, or facial recognition with barcode/RFID check-in and check-out and cloud-based transaction data.
  name: AccessNOW IoT Inventory
- description: In-house engineering, design, and fabrication of pump packages, measurement skids, and other engineered process and production equipment for energy and industrial customers.
  name: Engineering, Design and Fabrication
- description: DNOW and MRC Global announced a definitive all-stock merger agreement on June 26, 2025 valued at approximately $1.5 billion, which will materially expand DNOW's PVF distribution footprint.
  name: Pending MRC Global Merger
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/now.png
integrations:
- description: shop.dnow.com integrates to customer ERP and procurement platforms (e.g. SAP, Oracle, Ariba, Coupa, SciQuest-class systems) via cXML or OCI punchout / roundtrip configured per customer.
  name: Customer ERP Systems (cXML / OCI)
- description: Badge readers, keypads, facial-recognition units, barcode scanners, and RFID readers feed inventory transactions into DNOW's cloud-based inventory and replenishment systems.
  name: AccessNOW Devices
- description: Customer-facing iOS and Android apps synchronize cart, order, and history data with the shop.dnow.com eCommerce account.
  name: DNOW Mobile Apps
- description: Pending all-stock merger announced June 26, 2025; once closed, MRC Global's PVF distribution and digital surfaces are expected to be combined with DNOW's DigitalNOW platform.
  name: MRC Global (Pending Merger)
layout: provider
modified: '2026-10-06'
name: DNOW
nav: Providers
network: true
overview: 'DNOW is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Industrial Distribution, Pipe Valves And Fittings, PVF, and Supply Chain.


  DNOW''s developer surface includes engineering blog, developer portal, and 9 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 13.2
      score: 4.7
      weight: 0.15
    base: 9.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.62
  coverage:
    artifact_dirs: 6
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 8.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 4.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/now/now-2026-06-20T190441.png
security:
- kind: domain-security
  name: DNOW Domain Security
  slug: now-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: now
tags:
- Energy
- Industrial Distribution
- Pipe Valves And Fittings
- PVF
- Supply Chain
- Procurement
- E-Commerce
- cXML
- OCI
- Punchout
- IoT
- Inventory
- Mobile App
- Engineered Equipment
use_cases:
- description: Drilling, completions, artificial lift, and production operators source PVF, valves, pumps, and instrumentation through DNOW branches and the DigitalNOW eCommerce platform.
  name: Upstream Oil and Gas Procurement
- description: Pipelines, gas processing plants, refineries, and chemical plants source pipe, valves, fittings, electrical, and instrumentation supplies.
  name: Midstream and Downstream Supply
- description: Industrial and manufacturing customers procure tools, safety / PPE, paint and coatings, electrical, and facilities supplies through DNOW branches and shop.dnow.com.
  name: Industrial MRO and Facilities
- description: Enterprise buyers using SAP, Oracle, Ariba, Coupa, or similar procurement systems punch out to shop.dnow.com via cXML / OCI and round carts back into their ERP for PO automation.
  name: ERP-Driven Procurement
- description: Operators specify and order pump packages, measurement and production skids, and other engineered equipment using the eSpec configurator and DNOW engineering services.
  name: Engineered Equipment Packaging
- description: Site operators deploy AccessNOW units to control 24/7 access to consumables, tools, and safety equipment with cloud-based transaction visibility.
  name: Vendor-Managed Tool Cribs
website: https://www.dnow.com
---
