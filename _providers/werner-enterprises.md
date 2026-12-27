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
artifact_total: 16
common:
- group: auth
  href: https://artifacts.apis.io/werner-enterprises/security/werner-enterprises-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/werner-enterprises-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/werner-enterprises
- group: company
  title: ''
  type: Website
  url: https://www.werner.com/
- group: start
  title: Werner Bridge Freight Platform
  type: Portal
  url: https://www.wernerbridge.com/
- group: start
  title: Customer ePortal
  type: Portal
  url: https://www.werner.com/customer-eportal/
- group: docs
  title: ''
  type: Documentation
  url: https://www.werner.com/
- group: company
  title: ''
  type: Blog
  url: https://www.werner.com/feed/
created: '2026-03-24'
description: Werner Enterprises is a leading transportation and logistics company providing truckload transportation services, logistics solutions, and supply chain management throughout North America. Founded in 1956 and headquartered in Omaha, Nebraska, Werner operates one of the largest fleets in the United States and offers freight brokerage, dedicated carriage, intermodal, and final-mile delivery services through its Werner Bridge℠ digital freight platform.
features:
- description: Cloud-based freight platform enabling real-time load booking, shipment tracking, and document management for shippers and carriers.
  name: Werner Bridge℠ Digital Freight Platform
- description: GPS tracking, cargo sensors, and in-container cameras provide real-time freight visibility throughout the supply chain.
  name: Real-Time Shipment Tracking
- description: Electronic Data Interchange support for purchase orders, invoices, shipment notifications, and other B2B document exchange with over 700 trading partners.
  name: EDI Integration
- description: APIs at the center of HR, billing, and transport management system integrations enabling driver hour tracking, safety monitoring, and fleet maintenance.
  name: API-First Integration
- description: Enterprise-wide "Cloud First, Cloud Now" technology strategy leveraging modern cloud architecture for scalability and resilience.
  name: Cloud First Strategy
- description: Supports dry van, temperature-controlled, intermodal, final-mile, dedicated, and expedited freight across North America.
  name: Multi-Modal Transportation
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/werner-enterprises.png
integrations:
- description: B2B EDI platform supporting ANSI X12 transaction sets for freight tendering, shipment status, invoicing, and partner connectivity with 700+ trading partners.
  name: EDI (Electronic Data Interchange)
- description: HR system integration via API enabling employee data synchronization, payroll, and workforce management.
  name: Workday
- description: Real-time shipment visibility, predictive freight-matching, automated booking, and electronic document capture via Trucker Tools platform.
  name: Trucker Tools
- description: IT service management and operations integration through ServiceNow platform for enterprise workflows.
  name: ServiceNow
- description: Modern cloud-based B2B/EDI platform replacing legacy mainframe EDI systems as part of Werner's Cloud First strategy.
  name: PartnerLinQ
layout: provider
modified: '2026-05-03'
name: Werner Enterprises
nav: Providers
network: true
overview: 'Werner Enterprises is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Transportation, Logistics, Freight, Supply Chain, and Trucking.


  Werner Enterprises'' developer surface includes developer portal, documentation, engineering blog, and 4 more developer resources.'
press:
- date: ''
  title: How Werner Enterprises Enhance Customer Experiences ...
  url: https://www.salesforce.com/events/webinars/werner-enhances-customer-experiences/
- date: ''
  title: Werner Acquires FirstFleet, Expands Dedicated Carrier ...
  url: https://www.linkedin.com/posts/werner-enterprises_teamblue-wernerproud-activity-7422286167414353920-XsRV
- date: ''
  title: Werner Enterprises - Technology Advancements
  url: https://www.werner.com/blog/logistics/technology-advancements-and-our-commitment-to-the-future/
- date: ''
  title: Utilizing Machine Learning For Predictive Maintenance
  url: https://www.werner.com/blog/werner-edge-blog/utilizing-machine-learning-for-predictive-maintenance/
- date: ''
  title: Werner Enterprises and Kodiak Robotics Collaborate to ...
  url: https://www.prnewswire.com/news-releases/werner-enterprises-and-kodiak-robotics-collaborate-to-run-247-long-haul-autonomous-freight-operations-301636326.html
random_paper: 28
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    base: 7.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.26
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 6.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/werner-enterprises/werner-enterprises-2026-06-20T201355.png
security:
- kind: domain-security
  name: Werner Enterprises Domain Security
  slug: werner-enterprises-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: werner-enterprises
tags:
- Transportation
- Logistics
- Freight
- Supply Chain
- Trucking
- EDI
- Fortune 1000
use_cases:
- description: Automate load tendering, shipment tracking, and delivery confirmation through EDI and API integrations with Werner's TMS.
  name: Freight Shipping Automation
- description: Gain end-to-end shipment visibility with GPS tracking, status updates, and automated alerts via Werner Bridge and Customer ePortal.
  name: Real-Time Visibility
- description: Manage carrier relationships, capacity procurement, and load matching through Werner's freight brokerage platform.
  name: Carrier Management
- description: Optimize transportation spend and carrier mix using Werner's data analytics and logistics management capabilities.
  name: Supply Chain Optimization
website: https://www.werner.com/
---
