---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
  score: 4.2
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Transport Canada's only first-party public REST API. Returns safety-related recall records for vehicles, tires and child restraints recorded by the Defect Investigations and Recalls Division. The serv
  name: Transport Canada Vehicle Recalls Database API
  slug: transport-canada-vehicle-recalls-database-api
- description: 'Queryable Esri ArcGIS REST MapServer (currentVersion 10.81) published by Transport Canada through the Government of Canada geospatial platform, covering Canadian airports served by NAV CANADA control '
  name: Transport Canada Canadian Airports ArcGIS REST API
  slug: transport-canada-canadian-airports-arcgis-rest-api
- description: OGC Web Map Service 1.3.0 endpoint for the same Canadian Airports with Air Navigation Services layer. GetCapabilities returns a conformant WMS_Capabilities document declaring GetMap, GetFeatureInfo an
  name: Transport Canada Canadian Airports OGC WMS
  slug: transport-canada-canadian-airports-wms
artifact_total: 5
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://tc.canada.ca/en/rss.xml
- group: auth
  href: https://artifacts.apis.io/transport-canada/security/transport-canada-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/transport-canada-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/transport-canada/authentication/transport-canada-authentication.yml
  title: ''
  type: Authentication
  url: authentication/transport-canada-authentication.yml
- group: design
  href: https://artifacts.apis.io/transport-canada/conventions/transport-canada-conventions.yml
  title: ''
  type: Conventions
  url: conventions/transport-canada-conventions.yml
- group: design
  href: https://artifacts.apis.io/transport-canada/errors/transport-canada-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/transport-canada-problem-types.yml
- group: design
  href: https://artifacts.apis.io/transport-canada/lifecycle/transport-canada-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/transport-canada-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/transport-canada/conformance/transport-canada-conformance.yml
  title: ''
  type: Conformance
  url: conformance/transport-canada-conformance.yml
- group: design
  href: https://artifacts.apis.io/transport-canada/data-model/transport-canada-data-model.yml
  title: ''
  type: DataModel
  url: data-model/transport-canada-data-model.yml
- group: build
  href: https://artifacts.apis.io/transport-canada/packages/transport-canada-packages.yml
  title: ''
  type: Packages
  url: packages/transport-canada-packages.yml
- group: agent
  href: https://artifacts.apis.io/transport-canada/well-known/transport-canada-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/transport-canada-well-known.yml
- group: agent
  href: https://artifacts.apis.io/transport-canada/llms/transport-canada-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/transport-canada-llms.txt
- group: company
  title: ''
  type: Website
  url: https://tc.canada.ca/en
- group: docs
  title: ''
  type: Documentation
  url: https://tc.canada.ca/en/aviation
- group: other
  title: ''
  type: OpenData
  url: https://open.canada.ca/data/en/organization/tc
- group: other
  title: ''
  type: BulkDownload
  url: https://opendatatc.tc.canada.ca/
- group: commercial
  title: ''
  type: License
  url: https://open.canada.ca/en/open-government-licence-canada
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.canada.ca/en/transparency/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.canada.ca/en/transparency/privacy.html
- group: operate
  title: Contact Transport Canada
  type: Support
  url: https://tc.canada.ca/en/corporate-services/contact-transport-canada
- group: company
  title: Transport Canada newsroom
  type: News
  url: https://www.canada.ca/en/transport-canada/news.html
- group: other
  title: Acts and Regulations
  type: Regulations
  url: https://tc.canada.ca/en/corporate-services/acts-regulations
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tc-ca
- group: start
  title: Canadian Civil Aircraft Register (CCARCS)
  type: Registry
  url: https://wwwapps.tc.gc.ca/saf-sec-sur/2/ccarcs-riacc/RchSimp.aspx
- group: start
  title: Civil Aviation Daily Occurrence Reporting System (CADORS)
  type: Registry
  url: https://wwwapps.tc.gc.ca/saf-sec-sur/2/cadors-screaq/
- group: other
  title: Civil Aviation Daily Occurrence Report System
  type: Dataset
  url: https://open.canada.ca/data/en/dataset/a348c1d1-2392-4595-b5e2-c6a244a7e87f
- group: other
  title: Air Cargo Security (ACS) Program - Members List
  type: Dataset
  url: https://open.canada.ca/data/en/dataset/d9391250-c2fa-47ed-9216-aa38eb449aaf
- group: other
  title: Drone Flight School
  type: Dataset
  url: https://open.canada.ca/data/en/dataset/de913542-af6f-418c-b63f-77bcf2c72393
- group: docs
  title: Open Government CKAN Action API
  type: Documentation
  url: https://open.canada.ca/en/access-our-application-programming-interface-api
- group: commercial
  href: https://artifacts.apis.io/transport-canada/terms/transport-canada-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/transport-canada-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/transport-canada/data-license/transport-canada-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/transport-canada-data-license.yml
created: '2026-07-28'
description: 'Transport Canada (Transports Canada) is the federal department that regulates aviation, marine, rail and road transportation in Canada under the Aeronautics Act and the Canadian Aviation Regulations. In travel it is the safety-and-security regulator rather than a participant in distribution — it certifies air operators, registers aircraft on the Canadian Civil Aircraft Register, licenses pilots and drone operators, runs the Civil Aviation Daily Occurrence Reporting System (CADORS) and the Air Cargo Security program, and publishes the Canadian airports layer. It sits entirely outside the GDS/NDC distribution chain; airline economic licensing, all-in fare advertising and the Air Passenger Protection Regulations belong to the separate Canadian Transportation Agency. Its API posture is thin but genuinely open — no developer portal exists at tc.canada.ca, developer./developers./docs. subdomains do not resolve, and no OpenAPI is published anywhere. What does exist is real and ungated:
  a self-describing JSON/XML Vehicle Recalls Database API at data.tc.gc.ca, an ArcGIS REST and OGC WMS service for Canadian airports with air navigation services, and bulk CSV/XML extracts of CADORS, the Air Cargo Security members list and the vessel registers, all indexed through the Treasury-Board-operated open.canada.ca CKAN Action API under the Open Government Licence – Canada. No key, no account, no accreditation, no contract.'
image: https://tc.canada.ca/favicon.ico
layout: provider
modified: '2026-10-06'
name: Transport Canada
nav: Providers
network: true
overview: 'Transport Canada is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Canada, Aviation, Regulator, and Government.


  Transport Canada''s developer surface includes authentication, documentation, support, product news, and 26 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 22.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 13.3
      score: 18.7
      weight: 0.15
    base: 21.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.07
  coverage:
    artifact_dirs: 17
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 4.5
    contract_quality: 6.3
    developer_ergonomics: 32.6
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 22.1
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/transport-canada/transport-canada-2026-09-02T164136.png
security:
- kind: authentication
  name: Transport Canada Authentication
  slug: transport-canada-authentication
  summary_line: none · 0 schemes
- kind: domain-security
  name: Transport Canada Domain Security
  slug: transport-canada-domain-security
  summary_line: TLSv1.2 · HSTS · DNSSEC · DMARC
slug: transport-canada
tags:
- Travel
- Canada
- Aviation
- Regulator
- Government
- Airports
- Aircraft Registry
- Aviation Safety
- Drones
- Open Data
- Transportation
website: https://tc.canada.ca/en
---
