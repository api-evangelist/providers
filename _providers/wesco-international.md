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
artifact_total: 19
common:
- group: auth
  href: https://artifacts.apis.io/wesco-international/security/wesco-international-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/wesco-international-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/wesco-international/security/wesco-international-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wesco-international-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/WESCO-International
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wesco
- group: company
  title: ''
  type: Website
  url: https://www.wesco.com/
- group: start
  title: WESCO API Developer Portal
  type: DeveloperPortal
  url: https://apideveloper.wesco.com/s/
- group: start
  title: WESCO eCommerce Portal
  type: Portal
  url: https://buy.wesco.com/
- group: docs
  title: eProcurement Documentation
  type: Documentation
  url: https://buy.wesco.com/content/eProcurement
created: '2026-03-21'
description: WESCO International is a Fortune 500 leading provider of business-to-business distribution, logistics services, and supply chain solutions for electrical, industrial, communications, and utility customers worldwide. WESCO serves over 150,000 customers through a network of branches and distribution centers and provides comprehensive digital integration capabilities including EDI, punchout, cXML, and API connectivity for procurement automation.
features:
- description: Electronic Data Interchange with 700+ customer trading partners processing 270,000+ documents per month including purchase orders, acknowledgements, invoices, and advance ship notices.
  name: EDI Integration
- description: Customized PunchOut solution enabling procurement system integration so shopping carts are returned directly as purchase requisitions, supporting cXML and OCI standards.
  name: PunchOut Catalog
- description: Dedicated API developer portal at apideveloper.wesco.com providing programmatic access to WESCO's catalog, pricing, orders, and supply chain data.
  name: API Developer Portal
- description: Full-featured B2B eCommerce platform (buy.wesco.com) for online product ordering, account management, and order tracking.
  name: eCommerce Platform
- description: End-to-end supply chain solutions including vendor managed inventory, storeroom management, and point-of-use material management through vending solutions.
  name: Supply Chain Management
- description: CIF catalog and catalog exchange supporting Ariba, SAP, and Oracle procurement platforms with customized product catalogs and pricing.
  name: Catalog Integration
- description: Digital services platform (connect.wesco.com) providing integrated access to supply chain management tools, analytics, and digital procurement capabilities.
  name: WESCO Connect
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wesco-international.png
integrations:
- description: Native integration with SAP procurement and ERP systems for catalog exchange, purchase orders, and invoice processing.
  name: SAP
- description: Catalog and procurement integration with Oracle Procurement Cloud and Oracle ERP platforms.
  name: Oracle
- description: PunchOut and catalog integration with SAP Ariba procurement network for streamlined B2B purchasing.
  name: Ariba (SAP)
- description: Full EDI support for ANSI X12 transaction sets including 850 (Purchase Order), 855 (Order Acknowledgment), 810 (Invoice), and 856 (Advance Ship Notice).
  name: EDI/ANSI X12
- description: Commerce XML (cXML) support for PunchOut, catalog management, and order transactions with modern procurement platforms.
  name: cXML
layout: provider
modified: '2026-05-03'
name: WESCO International
nav: Providers
network: true
overview: 'WESCO International is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Distribution, Supply Chain, Electrical, Industrial, and Procurement.


  WESCO International''s developer surface includes developer portal, documentation, and 6 more developer resources.'
press:
- date: ''
  title: Wesco Named to Fortune's Inaugural AIQ50 List
  url: https://investors.wesco.com/news-releases/news-release-details/wesco-named-fortunes-inaugural-aiq50-list
- date: ''
  title: Wesco International Reports Fourth Quarter and Full Year ...
  url: https://investors.wesco.com/news-releases/news-release-details/wesco-international-reports-fourth-quarter-and-full-year-2025
- date: ''
  title: Wesco Named to Fortune's Inaugural AIQ50 List
  url: https://www.prnewswire.com/news-releases/wesco-named-to-fortunes-inaugural-aiq50-list-302665357.html
- date: ''
  title: Wesco International Reports First Quarter 2026 Results
  url: https://investors.wesco.com/news-releases/news-release-details/wesco-international-reports-first-quarter-2026-results
- date: ''
  title: Wesco International Reports Second Quarter 2025 Results
  url: https://investors.wesco.com/news-releases/news-release-details/wesco-international-reports-second-quarter-2025-results
random_paper: 30
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 9.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.11
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 8.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wesco-international/wesco-international-2026-10-11T195718.png
security:
- kind: domain-security
  name: WESCO International Domain Security
  slug: wesco-international-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: WESCO International Trust Center
  slug: wesco-international-trust-center
  summary_line: ISO 27001, PCI DSS
slug: wesco-international
tags:
- Distribution
- Supply Chain
- Electrical
- Industrial
- Procurement
- B2B
- EDI
- Fortune 500
use_cases:
- description: Automate purchase order creation, approval workflows, and vendor invoicing through EDI, cXML, and PunchOut integrations with major ERP and procurement platforms.
  name: Procurement Automation
- description: Maintain accurate product catalogs, pricing, and availability data within corporate procurement systems using WESCO's catalog exchange and API connectivity.
  name: Catalog Management
- description: Programmatically manage order lifecycle from quote to cash including order placement, status tracking, shipping notifications, and electronic invoicing.
  name: Order Management
- description: Automate inventory replenishment and storeroom management using WESCO's VMI programs integrated with facility management systems.
  name: Vendor Managed Inventory
- description: Gain real-time visibility into product availability, lead times, and shipment status across WESCO's global distribution network.
  name: Supply Chain Visibility
website: https://www.wesco.com/
---
