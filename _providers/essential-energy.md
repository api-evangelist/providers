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
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    openapi_examples: documented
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
  score: 8.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 4
  name: Essential Energy Agentic Access
  operation_count: 111
  slug: essential-energy-agentic-access
  summary_line: 111 operations · 4 acting · 4 human-in-the-loop
api_count: 3
apis:
- description: Anonymous, key-free ArcGIS REST FeatureServer endpoints publishing Essential Energy's physical distribution network as queryable geospatial features — poles (timber, concrete, metal, composite), spans
  name: Essential Energy Network Asset Feature Services
  slug: essential-energy-network-asset-feature-services
- description: Anonymous ArcGIS REST FeatureServer endpoints publishing Essential Energy's distributed energy resource hosting capacity — how much generation (GEN) and load (LOAD) the network can absorb — at substat
  name: Essential Energy Hosting Capacity Feature Services
  slug: essential-energy-hosting-capacity-feature-services
- description: Anonymous ArcGIS REST FeatureServer tables and layers publishing Essential Energy's regulated network planning data — zone substation summer and winter ratings and forecasts (DAPR_ZS_Summer_v2, DAPR_Z
  name: Essential Energy Network Planning and DAPR Feature Services
  slug: essential-energy-network-planning-feature-services
artifact_total: 15
common:
- group: auth
  href: https://artifacts.apis.io/essential-energy/security/essential-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/essential-energy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.essentialenergy.com.au/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/essential-energy
- group: start
  title: ''
  type: Portal
  url: https://essentialenergy.maps.arcgis.com/apps/webappviewer/index.html?id=947af3fb3749427e97a4824dcbd49980
- group: docs
  title: ''
  type: Documentation
  url: https://engage.essentialenergy.com.au/access-to-network-data
- group: docs
  title: ''
  type: Documentation
  url: https://dapr.essentialenergy.com.au/
- group: docs
  href: https://artifacts.apis.io/essential-energy/arcgis/essential-energy-arcgis-services-catalog.json
  title: ''
  type: Reference
  url: arcgis/essential-energy-arcgis-services-catalog.json
- group: docs
  href: https://artifacts.apis.io/essential-energy/arcgis/essential-energy-arcgis-public-items.json
  title: ''
  type: Reference
  url: arcgis/essential-energy-arcgis-public-items.json
- group: docs
  href: https://artifacts.apis.io/essential-energy/arcgis/essential-energy-arcgis-portal-self.json
  title: ''
  type: Reference
  url: arcgis/essential-energy-arcgis-portal-self.json
- group: docs
  href: https://artifacts.apis.io/essential-energy/arcgis/essential-energy-arcgis-rest-info.json
  title: ''
  type: Reference
  url: arcgis/essential-energy-arcgis-rest-info.json
- group: docs
  href: https://artifacts.apis.io/essential-energy/arcgis/essential-energy-service-capabilities.json
  title: ''
  type: Reference
  url: arcgis/essential-energy-service-capabilities.json
- group: docs
  href: https://artifacts.apis.io/essential-energy/arcgis/essential-energy-layer-field-schemas.json
  title: ''
  type: Reference
  url: arcgis/essential-energy-layer-field-schemas.json
- group: docs
  href: https://artifacts.apis.io/essential-energy/well-known/essential-energy-well-known.yml
  title: ''
  type: Reference
  url: well-known/essential-energy-well-known.yml
- group: auth
  href: https://artifacts.apis.io/essential-energy/authentication/essential-energy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/essential-energy-authentication.yml
- group: design
  href: https://artifacts.apis.io/essential-energy/conventions/essential-energy-conventions.yml
  title: ''
  type: Conventions
  url: conventions/essential-energy-conventions.yml
- group: design
  href: https://artifacts.apis.io/essential-energy/errors/essential-energy-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/essential-energy-problem-types.yml
- group: design
  href: https://artifacts.apis.io/essential-energy/lifecycle/essential-energy-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/essential-energy-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/essential-energy/conformance/essential-energy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/essential-energy-conformance.yml
- group: design
  href: https://artifacts.apis.io/essential-energy/vocabulary/essential-energy-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/essential-energy-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/essential-energy/data-model/essential-energy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/essential-energy-data-model.yml
- group: build
  href: https://artifacts.apis.io/essential-energy/examples/essential-energy-examples.yml
  title: ''
  type: Examples
  url: examples/essential-energy-examples.yml
- group: agent
  href: https://artifacts.apis.io/essential-energy/agentic-access/essential-energy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/essential-energy-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/essential-energy/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/essential-energy/llms/essential-energy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/essential-energy-llms.txt
- group: auth
  href: https://artifacts.apis.io/essential-energy/security/essential-energy-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/essential-energy-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.essentialenergy.com.au/about-us/corporate-governance/vulnerability-disclosure-policy
- group: operate
  title: ''
  type: Support
  url: https://www.essentialenergy.com.au/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.essentialenergy.com.au/media-centre/media-release
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.essentialenergy.com.au/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.essentialenergy.com.au/termsofuse
- group: other
  href: https://artifacts.apis.io/essential-energy/privacy/essential-energy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/essential-energy-privacy-policy.yml
created: '2026-07-27'
description: 'Essential Energy is a New South Wales Government-owned statutory corporation and the distribution network service provider (DNSP) for 95 per cent of the geographic area of NSW plus parts of southern Queensland — the poles, wires, substations and streetlights, not the retail energy contract. Headquartered in Port Macquarie and formed in 2011 out of the restructure of Country Energy, it sits in the regulated network layer of the Australian electricity value chain alongside Ausgrid and Endeavour Energy, under Australian Energy Regulator economic regulation. Its API posture splits cleanly and the split is the finding: Essential Energy publishes NO consumer data API and NO developer portal, and it is NOT a designated data holder under the Consumer Data Right energy regime — the CDR energy obligation lands on electricity retailers and AEMO, not on distributors, and Essential Energy does not appear anywhere in the public CDR energy data-holder brand register. What it does publish,
  anonymously and without a key, is a genuinely open grid-data surface: an ArcGIS Online organisation exposing 100 public ArcGIS REST FeatureServers covering network assets (poles, spans, cables, transformers, substations, streetlights, service points), DER hosting capacity for generation and load, zone substation and distribution feeder forecasts from the Distribution Annual Planning Report, and EV charging suitability analysis. Open market and network data, closed consumer data.'
examples:
- key_count: 6
  name: Essential Energy Dapr Zs Summer Query Response
  slug: essential-energy-dapr-zs-summer-query-response
- key_count: 1
  name: Essential Energy Error Invalid Field Response
  slug: essential-energy-error-invalid-field-response
- key_count: 8
  name: Essential Energy Hostingcapacity Gen Query Response
  slug: essential-energy-hostingcapacity-gen-query-response
- key_count: 3
  name: Essential Energy Service Areas Geojson Response
  slug: essential-energy-service-areas-geojson-response
- key_count: 2
  name: Essential Energy Substation Count Response
  slug: essential-energy-substation-count-response
image: https://www.essentialenergy.com.au/favicon.ico
layout: provider
modified: '2026-07-27'
name: Essential Energy
nav: Providers
network: true
overview: 'Essential Energy is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Australia, Utilities, Electricity, and Grid.


  Essential Energy''s developer surface includes developer portal, documentation, authentication, code examples, support, engineering blog, and 25 more developer resources.'
random_paper: 23
score:
  band: thin
  composite: 28.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.07
      facet: regulatory
      mean: 13.2
      score: 27.0
      weight: 0.15
    base: 26.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.48
  coverage:
    artifact_dirs: 19
    catalog_earned: 41.3
    catalog_earned_first_party: 0.0
    catalog_gap: 73.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 22.0
    contract_quality: 7.8
    developer_ergonomics: 45.9
    discoverability: 71.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 28.5
  provenance:
    agentic_access: derived
    conformance: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 27.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/essential-energy/essential-energy-2026-08-07T165022.png
security:
- kind: authentication
  name: Essential Energy Authentication
  slug: essential-energy-authentication
  summary_line: none · 2 schemes
- kind: domain-security
  name: Essential Energy Domain Security
  slug: essential-energy-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Essential Energy Vulnerability Disclosure
  slug: essential-energy-vulnerability-disclosure
  summary_line: Hackerone
skill_count: 3
skills:
- name: Pull Essential Energy regulated network planning forecasts (DAPR)
  slug: essential-energy-dapr-planning-forecast
  url: https://artifacts.apis.io/essential-energy/skills/essential-energy-dapr-planning-forecast.md
- name: Look up DER hosting capacity for a location on the Essential Energy network
  slug: essential-energy-der-hosting-capacity-lookup
  url: https://artifacts.apis.io/essential-energy/skills/essential-energy-der-hosting-capacity-lookup.md
- name: Query Essential Energy physical network assets in an area
  slug: essential-energy-network-asset-query
  url: https://artifacts.apis.io/essential-energy/skills/essential-energy-network-asset-query.md
slug: essential-energy
tags:
- Energy
- Australia
- Utilities
- Electricity
- Grid
- Network Distributor
- Open Data
- GIS
- DER
- Hosting Capacity
- EV Charging
- Renewables
- New South Wales
website: https://www.essentialenergy.com.au/
---
