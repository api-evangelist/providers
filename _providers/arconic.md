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
api_count: 5
apis:
- description: Rolled aluminum sheet, plate, and coil products serving aerospace, automotive, commercial transportation, packaging (can sheet, can end stock, tab stock), and industrial customers. Manufactured at int
  name: Arconic Rolled Products
  slug: arconic-rolled-products
- description: Hard-alloy aluminum extrusions for aerospace structural components, automotive and commercial transportation parts, and industrial applications. Includes seamless extruded tube, structural shapes, and
  name: Arconic Extrusions
  slug: arconic-extrusions
- description: Kawneer-branded architectural aluminum systems for commercial buildings — curtain walls, window walls, storefront framing, doors and entrances, architectural windows, sun control, overhead glazing, hu
  name: Arconic Building & Construction Systems (Kawneer)
  slug: arconic-building-construction-systems
- description: Reynobond aluminum composite panels (ACP) and Reynolux coated aluminum sheet for architectural cladding and rainscreen facade applications. Reynobond is offered in fire-resistant (FR / A2) and other c
  name: Arconic Reynobond / Reynolux Architectural Panels
  slug: arconic-reynobond-reynolux
- description: Catalog of more than 340 certified spectrochemical reference materials covering aluminum alloys for elemental analysis and laboratory calibration. Functions as a digital catalog and quoting portal; or
  name: Arconic Spectrochemical Certified Reference Materials
  slug: arconic-spectrochemical-reference-materials
artifact_total: 32
common:
- group: commercial
  href: https://artifacts.apis.io/arconic/plans/arconic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/arconic-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/arconic/rate-limits/arconic-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/arconic-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/arconic/finops/arconic-finops.yml
  title: ''
  type: FinOps
  url: finops/arconic-finops.yml
- group: auth
  href: https://artifacts.apis.io/arconic/security/arconic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arconic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.arconic.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/arconic
- group: company
  title: ''
  type: News
  url: https://www.arconic.com/news
- group: start
  title: ''
  type: Portal
  url: https://crms.arconic.com
created: '2026-05-23'
description: Arconic Corporation is an aluminum solutions company producing rolled aluminum sheet and plate, extrusions, and architectural building products for the aerospace, automotive, commercial transportation, building & construction, industrial, and packaging markets. Spun off from Alcoa in 2016, separated from Howmet Aerospace in 2020, and acquired by Apollo Global Management in August 2023 for approximately $5.2 billion, Arconic now operates as a private company headquartered in Pittsburgh, Pennsylvania. Key brands include Kawneer architectural systems and Reynobond aluminum composite panels.
features:
- description: Sheet, plate, and coil aluminum products engineered for aerospace, automotive, commercial transportation, packaging, and industrial customers.
  name: Rolled Aluminum Products
- description: Hard-alloy extruded shapes, seamless tube, and custom profiles for structural aerospace, automotive, and industrial applications.
  name: Aluminum Extrusions
- description: Kawneer-branded curtain walls, storefronts, entrances, and window systems for commercial and institutional buildings.
  name: Architectural Systems
- description: Reynobond aluminum composite panels and Reynolux coated sheet for architectural facades and rainscreen cladding.
  name: Composite Panels & Cladding
- description: Spectrochemical reference materials covering 340+ aluminum alloys for laboratory calibration and elemental analysis.
  name: Certified Reference Materials
- description: Operations across Canada, China, France, Germany, Hungary, the United Kingdom, and the United States.
  name: Global Manufacturing Footprint
finops:
- has_sources: true
  method: generated
  name: Arconic Finops
  primary_unit: ''
  service_category: Industrial / Metals
  slug: arconic-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/arconic.png
integrations:
- description: Arconic was acquired by funds managed by Apollo Global Management in August 2023 for approximately $5.2 billion and is now a privately held Apollo portfolio company.
  name: Apollo Global Management
- description: Arconic was spun off from Alcoa Inc. in November 2016; the rolled products, extrusions, and architectural systems businesses trace their lineage to Alcoa's downstream operations.
  name: Alcoa Lineage
- description: In April 2020, the predecessor Arconic Inc. separated into Howmet Aerospace (engineered products / fastening systems) and Arconic Corporation (rolled products, extrusions, building & construction systems).
  name: Howmet Aerospace Separation
- description: Kawneer products reach architects and general contractors through dealer, glazier, and architectural representative networks across North America.
  name: Kawneer Architectural Network
- description: Rolled products and extrusions are distributed through metal service centers and direct OEM supply agreements globally.
  name: Distributor & Service Center Network
layout: provider
modified: '2026-05-23'
name: Arconic
nav: Providers
network: true
overview: 'Arconic is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Aluminum, Manufacturing, Extrusions, Rolled Products, and Building Products.


  Arconic''s developer surface includes product news, developer portal, and 6 more developer resources.'
plans:
- name: Arconic Plans Pricing
  plan_count: 2
  slug: arconic-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 1
  name: Arconic Rate Limits
  slug: arconic-rate-limits
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 11.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.7
  coverage:
    artifact_dirs: 7
    catalog_earned: 39.0
    catalog_earned_first_party: 0.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 64.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 9.7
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
screenshot: https://apis.io/screenshots/arconic/arconic-2026-06-20T172414.png
security:
- kind: domain-security
  name: Arconic Domain Security
  slug: arconic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: arconic
solutions:
- description: Aluminum plate, sheet, and extruded structural components for commercial aircraft, defense platforms, and space applications.
  name: Aerospace & Defense
- description: Body sheet, structural extrusions, and heat-treated plate for passenger vehicles, light trucks, heavy trucks, and trailers.
  name: Automotive & Commercial Transportation
- description: Kawneer architectural systems, Reynobond composite panels, and Reynolux coated sheet for commercial buildings.
  name: Building & Construction
- description: Plate, sheet, and extrusions for general industrial machinery, tooling, and equipment manufacturers.
  name: Industrial Solutions
- description: Aluminum can body stock, can end stock, and tab stock for beverage and food packaging.
  name: Packaging
- description: Certified reference materials supporting elemental analysis laboratories across the aluminum and metals industry.
  name: Spectrochemical Reference Materials
tags:
- Aluminum
- Manufacturing
- Extrusions
- Rolled Products
- Building Products
- Architectural Systems
- Aerospace
- Automotive
- Packaging
use_cases:
- description: Aluminum sheet, plate, and extruded structural components for commercial and defense aircraft fuselage, wing, and airframe assemblies.
  name: Aerospace Structures
- description: Lightweighting aluminum sheet for automotive body panels, closures, and structural components used by major OEMs.
  name: Automotive Body Sheet
- description: Aluminum sheet and extrusions for tractor trailers, heavy trucks, rail, and other transportation equipment.
  name: Commercial Transportation
- description: Can body stock, can end stock, and tab stock supplied to beverage and food packaging customers.
  name: Beverage Packaging
- description: Kawneer curtain wall, storefront, and window systems plus Reynobond composite panels installed across commercial, institutional, and multifamily buildings.
  name: Commercial Building Facades
- description: High-purity aluminum and specialty plate for defense, aerospace, and industrial applications including the recent $57.5M high-purity aluminum capacity expansion.
  name: Industrial & Defense
website: https://www.arconic.com
---
