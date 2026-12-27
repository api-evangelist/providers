---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - finops
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Bonneville Power Administration Agentic Access
  operation_count: 25
  slug: bonneville-power-administration-agentic-access
  summary_line: 25 operations
api_count: 2
apis:
- description: The BPA GIS Data Hub provides publicly available geospatial data from Bonneville Power Administration. The hub is built on ArcGIS and supports data downloads in multiple formats including CSV, KML, Ge
  name: BPA GIS Data Hub API
  slug: gis-data-api
- description: BPA publishes real-time and historical wind and solar generation data for the Balancing Authority area. Data includes total wind generation, total solar generation, net generation, and load data avail
  name: BPA Wind and Solar Generation Data
  slug: wind-solar-data
- baseURL: https://services3.arcgis.com/Iz3chmSt4P7oOoZy/arcgis/rest
  baseurl_source: declared
  description: The Customers API from Bonneville Power Administration — 3 operation(s) for customers.
  name: Bonneville Power Administration Customers API
  slug: bonneville-power-administration-customers-api
- baseURL: https://services3.arcgis.com/Iz3chmSt4P7oOoZy/arcgis/rest
  baseurl_source: declared
  description: The Hydrology API from Bonneville Power Administration — 1 operation(s) for hydrology.
  name: Bonneville Power Administration Hydrology API
  slug: bonneville-power-administration-hydrology-api
- baseURL: https://services3.arcgis.com/Iz3chmSt4P7oOoZy/arcgis/rest
  baseurl_source: declared
  description: The Right of Way API from Bonneville Power Administration — 1 operation(s) for right of way.
  name: Bonneville Power Administration Right of Way API
  slug: bonneville-power-administration-right-of-way-api
- baseURL: https://services3.arcgis.com/Iz3chmSt4P7oOoZy/arcgis/rest
  baseurl_source: declared
  description: The Service Area API from Bonneville Power Administration — 1 operation(s) for service area.
  name: Bonneville Power Administration Service Area API
  slug: bonneville-power-administration-service-area-api
- baseURL: https://services3.arcgis.com/Iz3chmSt4P7oOoZy/arcgis/rest
  baseurl_source: declared
  description: The Transmission API from Bonneville Power Administration — 2 operation(s) for transmission.
  name: Bonneville Power Administration Transmission API
  slug: bonneville-power-administration-transmission-api
- baseURL: https://services3.arcgis.com/Iz3chmSt4P7oOoZy/arcgis/rest
  baseurl_source: declared
  description: The Catalog API from Bonneville Power Administration — 1 operation(s) for catalog.
  name: Bonneville Power Administration Catalog API
  slug: bonneville-power-administration-catalog-api
- baseURL: https://services3.arcgis.com/Iz3chmSt4P7oOoZy/arcgis/rest
  baseurl_source: declared
  description: The Collection API from Bonneville Power Administration — 2 operation(s) for collection.
  name: Bonneville Power Administration Collection API
  slug: bonneville-power-administration-collection-api
- baseURL: https://services3.arcgis.com/Iz3chmSt4P7oOoZy/arcgis/rest
  baseurl_source: declared
  description: The Geoservice-Beta API from Bonneville Power Administration — 6 operation(s) for geoservice-beta.
  name: Bonneville Power Administration Geoservice Beta API
  slug: bonneville-power-administration-geoservice-beta-api
- baseURL: https://services3.arcgis.com/Iz3chmSt4P7oOoZy/arcgis/rest
  baseurl_source: declared
  description: The OgcItem API from Bonneville Power Administration — 4 operation(s) for ogcitem.
  name: Bonneville Power Administration Ogc Item API
  slug: bonneville-power-administration-ogcitem-api
- baseURL: https://services3.arcgis.com/Iz3chmSt4P7oOoZy/arcgis/rest
  baseurl_source: declared
  description: The OgcItemAggregation API from Bonneville Power Administration — 1 operation(s) for ogcitemaggregation.
  name: Bonneville Power Administration Ogc Item Aggregation API
  slug: bonneville-power-administration-ogcitemaggregation-api
- baseURL: https://services3.arcgis.com/Iz3chmSt4P7oOoZy/arcgis/rest
  baseurl_source: declared
  description: The OgcRoot API from Bonneville Power Administration — 1 operation(s) for ogcroot.
  name: Bonneville Power Administration Ogc Root API
  slug: bonneville-power-administration-ogcroot-api
- baseURL: https://services3.arcgis.com/Iz3chmSt4P7oOoZy/arcgis/rest
  baseurl_source: declared
  description: The OgcRootConformance API from Bonneville Power Administration — 1 operation(s) for ogcrootconformance.
  name: Bonneville Power Administration Ogc Root Conformance API
  slug: bonneville-power-administration-ogcrootconformance-api
- baseURL: https://services3.arcgis.com/Iz3chmSt4P7oOoZy/arcgis/rest
  baseurl_source: declared
  description: The Queryable API from Bonneville Power Administration — 1 operation(s) for queryable.
  name: Bonneville Power Administration Queryable API
  slug: bonneville-power-administration-queryable-api
artifact_total: 37
collections:
- collection_type: open
  name: Bonneville Power Administration GIS Hub Customers API
  slug: open-bonneville-power-administration-customers-api
- collection_type: open
  name: Bonneville Power Administration GIS Hub Customers Hydrology API
  slug: open-bonneville-power-administration-hydrology-api
- collection_type: open
  name: Bonneville Power Administration GIS Hub Customers Right of Way API
  slug: open-bonneville-power-administration-right-of-way-api
- collection_type: open
  name: Bonneville Power Administration GIS Hub Customers Service Area API
  slug: open-bonneville-power-administration-service-area-api
- collection_type: open
  name: Bonneville Power Administration GIS Hub Customers Transmission API
  slug: open-bonneville-power-administration-transmission-api
- collection_type: open
  name: Bonneville Power Administration GIS Hub API
  slug: open-bonneville-power-administration
common:
- group: other
  href: https://artifacts.apis.io/bonneville-power-administration/overlays/bonneville-power-administration-data-search-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bonneville-power-administration-data-search-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/bonneville-power-administration/agentic-access/bonneville-power-administration-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bonneville-power-administration-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bonneville-power-administration/security/bonneville-power-administration-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bonneville-power-administration-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.bpa.gov/rss-feeds/news-feed-no-cp
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bonnevillepower
- group: company
  title: ''
  type: Website
  url: https://www.bpa.gov
- group: company
  title: ''
  type: About
  url: https://www.bpa.gov/about/
- group: other
  title: ''
  type: OpenData
  url: https://data-bpagis.hub.arcgis.com
- group: other
  title: ''
  type: DataDownload
  url: https://transmission.bpa.gov/business/operations/Wind/
- group: start
  title: ''
  type: CustomerPortal
  url: https://www.bpa.gov/energy-and-services/
- group: operate
  title: ''
  type: Contact
  url: https://www.bpa.gov/about/who-we-are/contact-form
- group: auth
  href: https://artifacts.apis.io/bonneville-power-administration/authentication/bonneville-power-administration-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bonneville-power-administration-authentication.yml
- group: design
  href: https://artifacts.apis.io/bonneville-power-administration/conventions/bonneville-power-administration-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bonneville-power-administration-conventions.yml
- group: design
  href: https://artifacts.apis.io/bonneville-power-administration/errors/bonneville-power-administration-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bonneville-power-administration-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bonneville-power-administration/lifecycle/bonneville-power-administration-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bonneville-power-administration-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bonneville-power-administration/conformance/bonneville-power-administration-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bonneville-power-administration-conformance.yml
- group: design
  href: https://artifacts.apis.io/bonneville-power-administration/data-model/bonneville-power-administration-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bonneville-power-administration-data-model.yml
- group: agent
  href: https://artifacts.apis.io/bonneville-power-administration/llms/bonneville-power-administration-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bonneville-power-administration-llms.txt
- group: agent
  href: https://artifacts.apis.io/bonneville-power-administration/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/bonneville-power-administration/mcp/bonneville-power-administration-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/bonneville-power-administration-mcp.yml
- group: operate
  href: https://artifacts.apis.io/bonneville-power-administration/rate-limits/bonneville-power-administration-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bonneville-power-administration-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bonneville-power-administration/plans/bonneville-power-administration-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bonneville-power-administration-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/bonneville-power-administration/finops/bonneville-power-administration-finops.yml
  title: ''
  type: FinOps
  url: finops/bonneville-power-administration-finops.yml
- group: auth
  href: https://artifacts.apis.io/bonneville-power-administration/security/bonneville-power-administration-vulnerability-disclosure.yml
  title: Vulnerability Disclosure Policy (DOE, linked from the bpa.gov footer)
  type: Security
  url: security/bonneville-power-administration-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bonneville-power-administration/security/bonneville-power-administration-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bonneville-power-administration-vulnerability-disclosure.yml
- group: other
  title: DCAT-US 1.1 catalog — 21 published BPA datasets
  type: DataCatalog
  url: https://data-bpagis.hub.arcgis.com/data.json
- group: design
  href: https://artifacts.apis.io/bonneville-power-administration/json-ld/bonneville-power-administration-dcat-us-catalog.json
  title: ''
  type: JSONLD
  url: json-ld/bonneville-power-administration-dcat-us-catalog.json
- group: docs
  title: ''
  type: Documentation
  url: https://data-bpagis.hub.arcgis.com
- group: docs
  title: ''
  type: APIReference
  url: https://data-bpagis.hub.arcgis.com/api/search/definition/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bpa.gov/about/who-we-are/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.bpa.gov/about/who-we-are/contact-form
- group: other
  href: https://artifacts.apis.io/bonneville-power-administration/privacy/bonneville-power-administration-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bonneville-power-administration-privacy-policy.yml
created: '2024-11-25'
description: The Bonneville Power Administration (BPA) is a federal agency within the U.S. Department of Energy that markets wholesale electrical power from federal hydroelectric projects in the Pacific Northwest. BPA also operates and maintains about three-quarters of the high-voltage transmission in the Pacific Northwest. The agency provides publicly available GIS data, energy statistics, and operational data through its data hub and web services.
features:
- features:
  - ArcGIS REST API
  - GeoJSON Export
  - CSV Export
  - KML Export
  - GeoTIFF Export
  - Web Map Service (WMS)
  - Web Feature Service (WFS)
  name: GeoServices API
  url: https://data-bpagis.hub.arcgis.com
- features:
  - CSV Download
  - JSON Download
  - GeoJSON Download
  - Shapefile Download
  - KML Download
  name: Open Data Downloads
  url: https://data-bpagis.hub.arcgis.com
finops:
- has_sources: false
  method: generated
  name: Bonneville Power Administration Finops
  primary_unit: request
  service_category: API
  slug: bonneville-power-administration-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bonneville-power-administration.png
layout: provider
modified: '2026-09-06'
name: Bonneville Power Administration
nav: Providers
network: true
overview: 'Bonneville Power Administration publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Customers API, Hydrology API, Right of Way API, and 12 more. Tagged areas include Energy, Federal Government, GIS, Hydroelectric, and Pacific Northwest.


  The Bonneville Power Administration catalog on APIs.io includes 1 Spectral governance ruleset.


  Bonneville Power Administration''s developer surface includes engineering blog, authentication, documentation, API reference, support, and 27 more developer resources.'
plans:
- name: Bonneville Power Administration Plans Pricing
  plan_count: 0
  slug: bonneville-power-administration-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 1
  name: Bonneville Power Administration Rate Limits
  slug: bonneville-power-administration-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Bonneville Power Administration API Rules
  rule_count: 42
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 4
  slug: bonneville-power-administration-rules
score:
  band: thin
  composite: 37.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.89
      facet: regulatory
      mean: 13.2
      score: 25.8
      weight: 0.15
    base: 35.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.14
  coverage:
    artifact_dirs: 27
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 31.8
    contract_quality: 44.9
    developer_ergonomics: 36.6
    discoverability: 66.1
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 37.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 38.5
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 25.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/bonneville-power-administration/bonneville-power-administration-2026-06-20T173608.png
security:
- kind: authentication
  name: Bonneville Power Administration Authentication
  slug: bonneville-power-administration-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Bonneville Power Administration Domain Security
  slug: bonneville-power-administration-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Bonneville Power Administration Vulnerability Disclosure
  slug: bonneville-power-administration-vulnerability-disclosure
  summary_line: Hackerone
skill_count: 3
skills:
- name: discover-bpa-datasets
  slug: bonneville-power-administration-discover-datasets
  url: https://artifacts.apis.io/bonneville-power-administration/skills/bonneville-power-administration-discover-datasets.md
- name: identify-bpa-serving-utility
  slug: bonneville-power-administration-identify-serving-utility
  url: https://artifacts.apis.io/bonneville-power-administration/skills/bonneville-power-administration-identify-serving-utility.md
- name: map-bpa-transmission-corridor
  slug: bonneville-power-administration-map-transmission-corridor
  url: https://artifacts.apis.io/bonneville-power-administration/skills/bonneville-power-administration-map-transmission-corridor.md
slug: bonneville-power-administration
tags:
- Energy
- Federal Government
- GIS
- Hydroelectric
- Pacific Northwest
- Power
- Transmission
- Wind
use_cases:
- features:
  - Geospatial Data Download
  - Map Visualization
  - Service Area Data
  - Transmission Infrastructure Mapping
  - Energy Facility Locations
  name: GIS Data Analysis
  url: https://data-bpagis.hub.arcgis.com
- features:
  - Wind Generation Data
  - Solar Generation Data
  - Real-Time Generation Monitoring
  - Historical Data Access
  - Grid Load Tracking
  name: Renewable Energy Monitoring
  url: https://transmission.bpa.gov/business/operations/Wind/
- features:
  - Transmission Availability
  - Hourly Firm Data
  - System Load Monitoring
  - Grid Operations Data
  name: Transmission System Monitoring
  url: https://www.bpa.gov/energy-and-services/transmission/
website: https://www.bpa.gov
---
