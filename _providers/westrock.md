---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.westrock.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.smurfitwestrock.com/?redirect_source=westrock.com — a different registrable domain (westrock.com -> smurfitwestrock.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
artifact_total: 16
common:
- group: auth
  href: https://artifacts.apis.io/westrock/security/westrock-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/westrock-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/westrockcompany
- group: company
  title: ''
  type: Website
  url: https://www.westrock.com
- group: start
  title: ''
  type: Portal
  url: https://www.westrock.com/company/supplier-resources
- group: start
  title: ''
  type: GettingStarted
  url: https://www.westrock.com/company/supplier-resources/coupa-electronic-supplier-connectivity
- group: company
  title: ''
  type: Blog
  url: https://www.westrock.com/news
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.westrock.com/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.westrock.com/privacy-policy
- group: other
  href: https://artifacts.apis.io/westrock/privacy/westrock-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/westrock-privacy-policy.yml
created: '2026-03-24'
description: WestRock (now Smurfit Westrock following its 2024 merger with Smurfit Kappa) is one of the world's largest paper and packaging companies. The company provides differentiated paper and packaging solutions including corrugated containers, consumer packaging, displays, and specialty packaging. WestRock serves consumer and industrial markets with an integrated supply chain connecting mills, converting operations, and customers globally.
features:
- description: Full-service corrugated container design and manufacturing for e-commerce, retail, and industrial shipping applications.
  name: Corrugated Packaging
- description: Folding cartons, multi-pack carriers, and paperboard packaging for food and beverage, healthcare, and consumer goods brands.
  name: Consumer Packaging
- description: Digital packaging solutions with QR codes, NFC technology, and digital watermarking enabling product authentication and consumer engagement.
  name: Connected Packaging
- description: Electronic supplier connectivity platform supporting purchase order processing, invoicing, and advance ship notifications via cXML.
  name: Coupa Supplier Portal
- description: Renewable, recyclable, and compostable packaging materials with science-based sustainability targets and circular economy commitments.
  name: Sustainable Packaging
- description: Electronic Data Interchange connectivity for high-volume trading partners supporting order management, invoicing, and logistics transactions.
  name: EDI Integration
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/westrock.png
integrations:
- description: Coupa Supplier Portal (CSP) integration for electronic purchase orders, invoices, and advance ship notices via cXML data exchange.
  name: Coupa
- description: EDI compliance integration supporting ANSI X12 transaction sets for high-volume customer and supplier transactions.
  name: EDI Network
- description: Enterprise resource planning integration for mill operations, converting facilities, and financial management.
  name: SAP ERP
- description: Supply chain planning platform providing a digital twin of the network linking mills, converters, warehouses, and customers.
  name: o9 Solutions
layout: provider
modified: '2026-05-03'
name: WestRock
nav: Providers
network: true
overview: 'WestRock is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Packaging, Paper, Containers, Manufacturing, and Supply Chain.


  WestRock''s developer surface includes developer portal, getting-started guide, engineering blog, and 6 more developer resources.'
press:
- date: ''
  title: Celonis and Smurfit Westrock Unlock Significant Value by ...
  url: https://www.celonis.com/news/press/celonis-and-smurfit-westrock-unlock-significant-value-optimizing-inventory-management
- date: ''
  title: Smurfit Westrock unveils medium-term plan to accelerate ...
  url: https://www.packagingdive.com/news/smurfit-westrock-q4-full-year-2025-earnings/811878/
- date: ''
  title: Smurfit Westrock Innovation |A Sustainable Packaging ...
  url: https://www.westrock.com/innovation
- date: ''
  title: 2023 Sustainability Report
  url: http://www.westrock.com/-/media/pdf/sustainability/westrock-sustainability-report-2023.pdf
- date: ''
  title: Smurfit Westrock launches prototype of glueline-free ...
  url: https://www.smurfitwestrock.com/newsroom/press-releases/2026/smurfit-westrock-launches-prototype-of-glueline-free-packaging-solution
random_paper: 2
score:
  band: minimal
  composite: 5.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 7.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.61
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 5.6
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
screenshot: https://apis.io/screenshots/westrock/westrock-2026-10-11T194818.png
security:
- kind: domain-security
  name: WestRock Domain Security
  slug: westrock-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: westrock
tags:
- Packaging
- Paper
- Containers
- Manufacturing
- Supply Chain
- Fortune 500
use_cases:
- description: Custom-designed corrugated packaging for e-commerce shipments optimized for dimensional weight pricing and damage prevention.
  name: E-Commerce Fulfillment
- description: Display-ready packaging solutions designed to transition from shipping container to retail shelf without repacking.
  name: Retail Shelf-Ready Packaging
- description: Paperboard and packaging solutions for quick-service restaurants, food delivery, and foodservice distribution.
  name: Food Service Packaging
- description: Digital supply chain connectivity for order-to-invoice automation with manufacturing customers and retail trading partners.
  name: Supply Chain Integration
- description: Connected packaging with digital watermarks and authentication features to combat counterfeiting and support product recalls.
  name: Brand Protection
website: https://www.westrock.com
---
