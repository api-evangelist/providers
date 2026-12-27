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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: EPCOR Agentic Access
  operation_count: 115
  slug: epcor-agentic-access
  summary_line: 115 operations
api_count: 1
apis:
- description: The Green Button energy-data service EPCOR operates for its three Ontario service areas (Aylmer-area natural gas, Collingwood-area and Kincardine-area electricity) to satisfy Ontario's O. Reg. 633/21.
  name: EPCOR Ontario Green Button (Download My Data / Connect My Data)
  slug: epcor-ontario-green-button
- baseURL: https://services6.arcgis.com/Ji2rusuWXDFSqNsP/ArcGIS/rest/services
  baseurl_source: declared
  description: Municipal boundary reference layers.
  name: EPCOR Boundaries API
  slug: epcor-boundaries-api
- baseURL: https://services6.arcgis.com/Ji2rusuWXDFSqNsP/ArcGIS/rest/services
  baseurl_source: declared
  description: Service directory.
  name: EPCOR Catalog API
  slug: epcor-catalog-api
- baseURL: https://services6.arcgis.com/Ji2rusuWXDFSqNsP/ArcGIS/rest/services
  baseurl_source: declared
  description: Water infrastructure construction projects.
  name: EPCOR Infrastructure API
  slug: epcor-infrastructure-api
- baseURL: https://services6.arcgis.com/Ji2rusuWXDFSqNsP/ArcGIS/rest/services
  baseurl_source: declared
  description: Edmonton electricity distribution outages (active, planned and point features).
  name: EPCOR Power Outages API
  slug: epcor-power-outages-api
- baseURL: https://services6.arcgis.com/Ji2rusuWXDFSqNsP/ArcGIS/rest/services
  baseurl_source: declared
  description: EPCOR Water USA service area boundaries.
  name: EPCOR Service Areas API
  slug: epcor-service-areas-api
- baseURL: https://services6.arcgis.com/Ji2rusuWXDFSqNsP/ArcGIS/rest/services
  baseurl_source: declared
  description: EPCOR Water USA district outage points (Arizona and New Mexico).
  name: EPCOR Us Water Outages API
  slug: epcor-us-water-outages-api
- baseURL: https://services6.arcgis.com/Ji2rusuWXDFSqNsP/ArcGIS/rest/services
  baseurl_source: declared
  description: Canadian water outages, main breaks and field events.
  name: EPCOR Water Outages API
  slug: epcor-water-outages-api
artifact_total: 24
collections:
- collection_type: open
  name: EPCOR Public Outage and Service Area Feature Services (ArcGIS REST)
  slug: open-epcor-outages-arcgis
common:
- group: agent
  href: https://artifacts.apis.io/epcor/skills/epcor-check-edmonton-power-outages.md
  title: ''
  type: AgentSkill
  url: skills/epcor-check-edmonton-power-outages.md
- group: agent
  href: https://artifacts.apis.io/epcor/skills/epcor-track-water-outages-and-projects.md
  title: ''
  type: AgentSkill
  url: skills/epcor-track-water-outages-and-projects.md
- group: agent
  href: https://artifacts.apis.io/epcor/skills/epcor-map-us-water-districts.md
  title: ''
  type: AgentSkill
  url: skills/epcor-map-us-water-districts.md
- group: agent
  href: https://artifacts.apis.io/epcor/agentic-access/epcor-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/epcor-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/epcor/security/epcor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/epcor-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/epcor/authentication/epcor-authentication.yml
  title: ''
  type: Authentication
  url: authentication/epcor-authentication.yml
- group: design
  href: https://artifacts.apis.io/epcor/conventions/epcor-conventions.yml
  title: ''
  type: Conventions
  url: conventions/epcor-conventions.yml
- group: design
  href: https://artifacts.apis.io/epcor/errors/epcor-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/epcor-problem-types.yml
- group: design
  href: https://artifacts.apis.io/epcor/lifecycle/epcor-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/epcor-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/epcor/conformance/epcor-conformance.yml
  title: ''
  type: Conformance
  url: conformance/epcor-conformance.yml
- group: design
  href: https://artifacts.apis.io/epcor/data-model/epcor-data-model.yml
  title: ''
  type: DataModel
  url: data-model/epcor-data-model.yml
- group: build
  href: https://artifacts.apis.io/epcor/packages/epcor-packages.yml
  title: ''
  type: Packages
  url: packages/epcor-packages.yml
- group: agent
  href: https://artifacts.apis.io/epcor/llms/epcor-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/epcor-llms.txt
- group: agent
  href: https://artifacts.apis.io/epcor/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://www.epcor.com/
- group: company
  title: ''
  type: Website
  url: https://www.epcor.com/ca/en.html
- group: company
  title: ''
  type: Website
  url: https://www.epcor.com/us/en.html
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/epcor
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/epcor
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/epcor
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/epcor
- group: start
  title: ''
  type: Portal
  url: https://customerportal.epcor.com/app/
- group: operate
  title: ''
  type: StatusPage
  url: https://outages.epcor.com/
- group: operate
  title: ''
  type: Support
  url: https://www.epcor.com/ca/en/ab/edmonton/contact-edmonton.html
- group: company
  title: ''
  type: Blog
  url: https://www.epcor.com/ca/en/news.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.epcor.com/ca/en/about/policies/privacy-policy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.epcor.com/ca/en/about/policies/terms-of-use.html
- group: company
  title: ''
  type: About
  url: https://www.epcor.com/Pages/about-epcor-ontario.aspx
- group: commercial
  href: https://artifacts.apis.io/epcor/terms/epcor-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/epcor-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/epcor/privacy/epcor-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/epcor-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/epcor/eligibility/epcor-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/epcor-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/epcor/data-license/epcor-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/epcor-data-license.yml
created: '2026-07-27'
description: 'EPCOR Utilities Inc. is a municipally owned Canadian utility headquartered in Edmonton, Alberta, wholly owned by the City of Edmonton, that builds and operates electricity distribution and transmission, water and wastewater, and natural gas distribution systems across Alberta, Ontario and British Columbia in Canada and in Arizona, New Mexico and Texas in the United States. In its Alberta home market it is both a wires company for Edmonton and, through EPCOR Energy Alberta, a regulated-rate electricity retailer, sitting at the distribution-and-retail end of the value chain rather than in generation (generation was spun out as Capital Power in 2009). EPCOR runs no developer programme: epcor.com publishes no developer portal, no API documentation, no OpenAPI and no llms.txt, and the developer., developers., api., docs. and data. subdomains do not resolve. It nonetheless operates two real programmatic surfaces. The first is compelled: the Green Button Download My Data and Connect
  My Data service its three Ontario service areas - natural gas in the Aylmer area and electricity in the Collingwood and Kincardine areas - must run under Ontario''s energy data regulation (O. Reg. 633/21), delivered behind a customer login and a third-party vendor registration portal, with EPCOR stating Green Button Alliance certification but publishing no base URI, no ESPI version and no technical contract. The second is accidental and entirely open: a public ArcGIS Online organization (owner epcor_outages) whose 36 production feature services - Edmonton power outage areas, Canadian water main breaks, water infrastructure projects, scheduled field events, and the outage and service-area layers for fourteen EPCOR Water USA districts in Arizona and New Mexico - answer anonymous ArcGIS REST queries with live data. EPCOR documents none of it, licenses none of it and announces none of it. The result is a utility that is open where a province compelled it, open where nobody noticed, and closed
  everywhere it would count as a product; wholesale market and system data still comes from AESO and IESO, not from EPCOR.'
examples:
- key_count: 5
  name: EPCOR Arcgis Error Responses
  slug: epcor-arcgis-error-responses
- key_count: 2
  name: EPCOR Arcgis Service Directory
  slug: epcor-arcgis-service-directory
- key_count: 1
  name: EPCOR Outage Map Config
  slug: epcor-outage-map-config
- key_count: 3
  name: EPCOR Power Outage Areas Geojson
  slug: epcor-power-outage-areas-geojson
- key_count: 10
  name: EPCOR Power Outage Areas Query
  slug: epcor-power-outage-areas-query
- key_count: 8
  name: EPCOR Water Canada Outages Query
  slug: epcor-water-canada-outages-query
image: https://www.epcor.com/content/dam/epcor/images/dm-images/logos-and-icons/epcor-logo.png
json_schemas:
- name: EPCOR public feature layer attributes
  property_count: 0
  slug: epcor-outage-features.schema
layout: provider
modified: '2026-07-27'
name: EPCOR
nav: Providers
network: true
overview: 'EPCOR publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Boundaries API, Catalog API, Infrastructure API, and 5 more. Tagged areas include Energy, Canada, Utilities, Electricity, and Natural Gas.


  The EPCOR catalog on APIs.io includes 1 Spectral governance ruleset.


  EPCOR''s developer surface includes authentication, developer portal, support, engineering blog, and 28 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: EPCOR API Rules
  rule_count: 49
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 3
  slug: epcor-rules
score:
  band: thin
  composite: 33.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 13.2
      score: 17.7
      weight: 0.15
    base: 32.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.36
  coverage:
    artifact_dirs: 27
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 31.8
    contract_quality: 18.8
    developer_ergonomics: 39.0
    discoverability: 64.3
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 33.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 7
      marker_coverage: 100.0
      total: 7
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 17.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/epcor/epcor-2026-08-07T164946.png
security:
- kind: authentication
  name: EPCOR Authentication
  slug: epcor-authentication
  summary_line: none/delegated-consent · 4 schemes
- kind: domain-security
  name: EPCOR Domain Security
  slug: epcor-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: Check EPCOR Edmonton power outages
  slug: epcor-check-edmonton-power-outages
  url: https://artifacts.apis.io/epcor/skills/epcor-check-edmonton-power-outages.md
- name: Map EPCOR Water USA districts and outages
  slug: epcor-map-us-water-districts
  url: https://artifacts.apis.io/epcor/skills/epcor-map-us-water-districts.md
- name: Obtain EPCOR Ontario Green Button customer energy data
  slug: epcor-request-ontario-green-button-data
  url: https://artifacts.apis.io/epcor/skills/epcor-request-ontario-green-button-data.md
- name: Track EPCOR water outages, main breaks and infrastructure projects
  slug: epcor-track-water-outages-and-projects
  url: https://artifacts.apis.io/epcor/skills/epcor-track-water-outages-and-projects.md
slug: epcor
tags:
- Energy
- Canada
- Utilities
- Electricity
- Natural Gas
- Water
- Green Button
- Smart Metering
- Grid
- Ontario
- Alberta
- Outages
- Geospatial
- Open Data
website: https://www.epcor.com/
---
