---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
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
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.2
  scored_at: '2026-12-20'
api_count: 2
apis:
- description: TJX Companies requires EDI compliance for all resale vendors, supporting purchase orders (850), purchase order acknowledgements (855), advanced shipping notices (856), invoices (810), motor carrier lo
  name: TJX EDI Integration
  slug: tjx-edi
- description: The TJX SupplierOne portal enables diverse supplier registration, certification tracking, and quarterly Tier II program reporting. Suppliers can complete vendor applications, provide business document
  name: TJX SupplierOne Diversity Portal
  slug: tjx-supplierone
artifact_total: 27
common:
- group: auth
  href: https://artifacts.apis.io/tjx/security/tjx-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/tjx-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tjx/security/tjx-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tjx-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/tjx/mcp/tjx-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tjx-mcp.yml
- group: auth
  href: https://artifacts.apis.io/tjx/well-known/tjx-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tjx-security.txt
- group: agent
  href: https://artifacts.apis.io/tjx/well-known/tjx-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tjx-well-known.yml
- group: other
  href: https://artifacts.apis.io/tjx/hosts/tjx-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tjx-hosts.yml
- group: other
  href: https://artifacts.apis.io/tjx/vendors/tjx-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tjx-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/tjx/plans/tjx-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tjx-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tjx/rate-limits/tjx-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tjx-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tjx/finops/tjx-finops.yml
  title: ''
  type: FinOps
  url: finops/tjx-finops.yml
- group: auth
  href: https://artifacts.apis.io/tjx/security/tjx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tjx-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tjx
- group: company
  title: ''
  type: Website
  url: https://www.tjx.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.tjx.com/mytjx/supplier/supplier.html
- group: start
  title: ''
  type: Portal
  url: https://www.mytjx.com/mytjx/supplier.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TJX
- group: other
  title: ''
  type: Suppliers
  url: https://diweb.dicentral.com/tjx/SignUp/GetStarted.aspx
coverage:
  checked: '2026-12-11'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found despite probing known API hosts.
  evidence:
  - status: 404
    url: https://api.tjx.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2024-11-27'
description: The TJX Companies, Inc. is an American multinational off-price department store corporation headquartered in Framingham, Massachusetts, ranked No. 80 on the 2024 Fortune 500 list. Operating over 4,800 stores across nine countries and three continents under brands including T.J. Maxx, Marshalls, HomeGoods, Sierra, HomeSense (US), and Winners, HomeSense, Marshalls (Canada), TJX provides supplier and vendor integration through EDI and web-based portal platforms. Supplier connectivity is handled via Oracle iSupplier, SupplierOne, and the DiCentral ASN Vendor Portal, supporting purchase orders, advanced shipping notices, invoicing, and payment tracking.
features:
- description: Web-based supplier self-service for invoice tracking, payment status, deduction management, and purchase order visibility.
  name: Oracle iSupplier Portal
- description: Electronic Data Interchange compliance for purchase orders (850), ASNs (856), invoices (810), and related transactions for resale suppliers.
  name: EDI Vendor Integration
- description: DiCentral-powered portal for creating and submitting advance shipping notices and managing compliance.
  name: ASN Vendor Portal
- description: Supplier diversity portal for diverse supplier registration, certification, and Tier II reporting.
  name: SupplierOne Diversity Registration
- description: Digital invoice submission via Transcepta integration, reducing paperwork and expediting payment cycles.
  name: Transcepta Electronic Invoicing
- description: Vendor integration covering all TJX banners including T.J. Maxx, Marshalls, HomeGoods, Sierra, HomeSense, Winners, and TK Maxx.
  name: Multi-Brand Vendor Support
finops:
- has_sources: true
  method: generated
  name: TJX Companies Finops
  primary_unit: ''
  service_category: Retail
  slug: tjx-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tjx.png
integrations:
- description: EDI integration and compliance platform for TJX vendor connectivity.
  name: SPS Commerce
- description: ASN Vendor Portal and EDI integration provider powering TJX's vendor shipping notice system.
  name: DiCentral
- description: EDI integration platform supporting TJX vendor compliance requirements.
  name: Zenbridge
- description: Order management and EDI integration connector for TJX Companies.
  name: Pipe17
- description: Electronic invoicing platform for TJX supplier invoice submission.
  name: Transcepta
- description: Oracle-based supplier portal for invoice management and purchase order tracking.
  name: Oracle iSupplier
- description: EDI integration solution for TJX trading partner compliance.
  name: Cleo
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.spscommerce.com over HTTP.
  name: TJX Companies MCP Server
  slug: tjx
modified: '2026-07-25'
name: TJX Companies
nav: Providers
network: true
overview: 'TJX Companies is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Retail, Off-Price, Fortune 100, Supply Chain, and EDI.


  TJX Companies'' developer surface includes documentation, developer portal, and 15 more developer resources.'
plans:
- name: TJX Companies Plans Pricing
  plan_count: 1
  slug: tjx-plans-pricing
press:
- date: ''
  title: 'TJX Companies'' AI Strategy: Analysis of Dominance in Retail'
  url: https://www.klover.ai/tjx-companies-ai-strategy-analysis-of-dominance-in-retail/
- date: ''
  title: 'TJX Companies: Low-Tech Retailer Thrives Amid AI Bubble'
  url: https://www.linkedin.com/posts/redafarran_this-best-in-class-retailer-could-be-a-great-activity-7419666311129116672-gR0c
- date: ''
  title: Form 10-K for TJX Companies INC DE filed 04/02/2025
  url: https://investor.tjx.com/static-files/d01e59d1-c20c-494c-8d7b-6bd41a4db1a2
- date: ''
  title: TJX Companies Archives
  url: https://www.intelligize.com/tag/tjx-companies/
- date: ''
  title: Retailers Embracing AI
  url: https://logisticsti.com/insights/f/retailers-embracing-ai
random_paper: 22
rate_limits:
- limit_count: 1
  name: TJX Companies Rate Limits
  slug: tjx-rate-limits
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 14.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.78
  coverage:
    artifact_dirs: 15
    catalog_earned: 36.0
    catalog_earned_first_party: 0.0
    catalog_gap: 79.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 4.2
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 70.0
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 9.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tjx/tjx-2026-06-20T195419.png
security:
- kind: domain-security
  name: TJX Companies Domain Security
  slug: tjx-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: TJX Companies Vulnerability Disclosure
  slug: tjx-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: tjx
tags:
- Retail
- Off-Price
- Fortune 100
- Supply Chain
- EDI
use_cases:
- description: Suppliers electronically submit invoices through iSupplier or Transcepta and track payment status in real time.
  name: Supplier Invoice Submission
- description: Suppliers receive and acknowledge purchase orders from TJX banners via EDI 850/855 transactions.
  name: Purchase Order Management
- description: Vendors create and submit ASNs (EDI 856) to notify TJX distribution centers of incoming shipments.
  name: Advance Shipping Notice
- description: Suppliers manage and dispute payment deductions through the Oracle iSupplier portal.
  name: Deduction Dispute Automation
- description: Diverse suppliers register, maintain certifications, and submit quarterly Tier II reports through SupplierOne.
  name: Supplier Diversity Reporting
- description: New vendors establish EDI connectivity via approved service providers and complete TJX's testing requirements.
  name: EDI Compliance Onboarding
website: https://www.tjx.com/
---
