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
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/builders-firstsource/security/builders-firstsource-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/builders-firstsource-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/builders-firstsource
- group: company
  title: ''
  type: Website
  url: https://www.bldr.com
- group: company
  title: ''
  type: InvestorRelations
  url: https://investors.bldr.com
- group: company
  title: ''
  type: Careers
  url: https://careers.bldr.com
- group: other
  title: ''
  type: DigitalPlatform
  url: https://www.bldr.com/digital-tools/mybldr
- group: company
  title: ''
  type: Blog
  url: https://www.bldr.com/resources/blog
created: '2026-03-21'
description: 'Builders FirstSource (NYSE: BLDR) is the nation''s largest supplier and manufacturer of structural building products, value-added components, and construction services to the professional market for single-family and multi-family construction. The company operates approximately 570 locations across 43 states with 28,000 team members, headquartered in Irving, Texas. Its product portfolio includes lumber, manufactured components, doors, windows, millwork, cabinets, and roofing, complemented by digital procurement and project management tools through the myBLDR platform.'
features:
- features:
  - Purchase Order Submission
  - Quote Review
  - Delivery Date Requests
  - Product Photo Tracking
  - Pre-Populated Quotes Integration
  - Supplier and Trade Access
  - Real-Time Markup Collaboration
  - Document Management
  name: myBLDR Platform
  url: https://www.bldr.com/digital-tools/mybldr
- features:
  - Pre-Cut Framing Components
  - Reduced Job Site Waste
  - Faster Framing Installation
  - Precision Manufacturing
  - Plan-Based Customization
  name: READY-FRAME System
  url: https://www.bldr.com
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/builders-firstsource.png
layout: provider
modified: '2026-04-21'
name: Builders FirstSource
nav: Providers
network: true
overview: 'Builders FirstSource is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Building Materials, Construction, Manufacturing, and Supply Chain.


  Builders FirstSource''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 5.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.33
  coverage:
    artifact_dirs: 4
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 46.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 3.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/builders-firstsource/builders-firstsource-2026-06-20T173748.png
security:
- kind: domain-security
  name: Builders FirstSource Domain Security
  slug: builders-firstsource-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: builders-firstsource
tags:
- Building Materials
- Construction
- Manufacturing
- Supply Chain
use_cases:
- features:
  - Centralized Project Tracking
  - Material Procurement Integration
  - Budget Tracking
  - Schedule Management
  - 3D Visualization from 2D Plans
  - Automated Notifications
  - QuickBooks Export
  - Team Access Controls
  name: Digital Project Management
  url: https://www.bldr.com/digital-tools/mybldr
- features:
  - Lumber and Plywood Supply
  - Manufactured Components (READY-FRAME)
  - Truss Manufacturing
  - Doors and Windows
  - Cabinets and Countertops
  - Roofing and Siding
  - Drywall and Insulation
  - Hardware and Tools
  name: Material Supply and Procurement
  url: https://www.bldr.com
- features:
  - Custom Builder Services
  - Drafting and Estimating
  - Delivery and Pickup
  - Installation Services
  - Window and Door Specialist Support
  - Design Center Showrooms
  - Millwork Manufacturing
  - Multi-Family Services
  name: Construction Services
  url: https://www.bldr.com
website: https://www.bldr.com
---
