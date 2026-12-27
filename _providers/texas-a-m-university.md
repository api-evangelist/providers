---
access_model:
  confidence: high
  label: Free
  onboarding: unknown
  pricing: free
  public: true
  source:
  - probe
  - plans
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.7
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: Public Esri ArcGIS Server operated by Texas A&M IT, serving campus base maps, ADA routes, construction, department search, transit lots, bike maps and event pedestrian/vehicle flow layers. The service
  name: Texas A&M IT ArcGIS REST Services
  slug: gis-arcgis-rest
- description: 'OAI-PMH 2.0 harvesting endpoint for OAKTrust, the Texas A&M University Libraries institutional repository. Verified 200 on 2026-09-01: repositoryName "OAKTrust", repositoryIdentifier oaktrust.library.'
  name: OAKTrust Institutional Repository — OAI-PMH
  slug: oaktrust-oaipmh
- description: Texas A&M University's registration in the InCommon identity federation, resolvable through InCommon's per-entity Metadata Query service under entityID urn:mace:incommon:tamu.edu. Verified 200 as appl
  name: InCommon Federation Registration
  slug: incommon-registration
- description: 'Texas A&M University System enterprise API to search, verify, create and update Universal Identification Numbers. Gated: access requires registering an application, subscribing to UIN Proxy Services v'
  name: UIN Services API
  slug: uin-services
- description: The Texas A&M academic catalog runs on Leepfrog CourseLeaf at catalog.tamu.edu. Its machine-readable course-detail route answered 200 as text/xml on 2026-09-01 for /ribbit/?page=getcourse.rjs&code=ENG
  name: Texas A&M Course Catalog (CourseLeaf)
  slug: course-catalog
- description: 'Texas A&M''s learning management system is Instructure Canvas: canvas.tamu.edu is a CNAME to texasam-vanity.instructure.com. The tenancy is a real institutional fact and is recorded here; the Canvas RE'
  name: Canvas Learning Management System (tenancy)
  slug: canvas-lms
- description: Texas A&M Libraries is a DataCite consortium organization (provider CXAU) whose record carries Texas A&M University's own ROR id, https://ror.org/01f5ytq51, and which owns the repository client TDL.TA
  name: DataCite Registrant — Texas A&M Libraries
  slug: datacite-membership
- description: Texas A&M University Libraries is Crossref member 14385, holding DOI prefix 10.21423 with 7,464 registered DOIs (706 current, 6,758 backfile) as of 2026-09-01. The same prefix is registered at DataCit
  name: Crossref Member — Texas A&M University Libraries
  slug: crossref-membership
- description: 'Texas A&M University is registered in the Research Organization Registry as https://ror.org/01f5ytq51, with domain tamu.edu, established 1876, types education and funder, and cross-references to GRID '
  name: ROR Registration
  slug: ror-registration
- baseURL: https://api.aggiemap.tamu.edu
  baseurl_source: contract
  conformant_ops: 1
  description: Campus dining locations and live status.
  name: Texas A&M University Dining API
  slug: texas-a-m-university-dining-api
- baseURL: https://idp.tamu.edu
  baseurl_source: contract
  description: SAML 2.0 identity federation metadata.
  name: Texas A&M University Federation API
  slug: texas-a-m-university-federation-api
- baseURL: https://geoservices.tamu.edu/Api/Geocode/V5/
  baseurl_source: declared
  description: Address to coordinate resolution with optional census intersection.
  name: Texas A&M University Geocoding API
  slug: texas-a-m-university-geocoding-api
- baseURL: https://veoride.geoservices.tamu.edu
  baseurl_source: contract
  description: Shared vehicle positions on campus.
  name: Texas A&M University Micromobility API
  slug: texas-a-m-university-micromobility-api
artifact_total: 27
common:
- group: company
  title: ''
  type: Website
  url: https://www.tamu.edu
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api-doc.sea.system.tamus.edu/
- group: docs
  title: ''
  type: Documentation
  url: https://geoservices.tamu.edu/Services/Geocode/WebService/Details/
- group: docs
  title: ''
  type: APIReference
  url: https://it.tamus.edu/uinmanager/api/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://geoservices.tamu.edu/About/Legal/TermsOfUse.aspx
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tamu.edu/statements/privacy.html
- group: operate
  title: ''
  type: Support
  url: https://it.tamu.edu/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tamu-edu
- group: build
  title: ''
  type: GitHub
  url: https://github.com/tamu-edu
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/TAMULib
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/texas-a-m-university/
- group: other
  title: ''
  type: ResearchRepository
  url: https://oaktrust.library.tamu.edu/server/oai/request?verb=Identify
- group: build
  title: ''
  type: LibraryCatalog
  url: https://library.tamu.edu/
- group: learn
  title: ''
  type: CourseCatalog
  url: https://catalog.tamu.edu/
- group: other
  title: ''
  type: IdentityFederation
  url: https://mdq.incommon.org/entities/urn%3Amace%3Aincommon%3Atamu.edu
- group: other
  title: ''
  type: ResearchComputing
  url: https://hprc.tamu.edu/
- group: other
  title: ''
  type: AIPolicy
  url: https://ai.tamu.edu/teach-with-ai/use-guidelines-and-ethics.html
- group: build
  title: ''
  type: AITooling
  url: https://it.tamu.edu/ai-services/index.html
- group: auth
  href: https://artifacts.apis.io/texas-a-m-university/security/texas-a-m-university-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/texas-a-m-university-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/texas-a-m-university/security/texas-a-m-university-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/texas-a-m-university-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/texas-a-m-university/plans/texas-a-m-university-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/texas-a-m-university-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/texas-a-m-university/rate-limits/texas-a-m-university-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/texas-a-m-university-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/texas-a-m-university/finops/texas-a-m-university-finops.yml
  title: ''
  type: FinOps
  url: finops/texas-a-m-university-finops.yml
- group: other
  href: https://artifacts.apis.io/texas-a-m-university/review.yml
  title: ''
  type: Review
  url: review.yml
- group: auth
  href: https://artifacts.apis.io/texas-a-m-university/authentication/texas-a-m-university-authentication.yml
  title: ''
  type: x-authentication
  url: authentication/texas-a-m-university-authentication.yml
- group: design
  href: https://artifacts.apis.io/texas-a-m-university/errors/texas-a-m-university-errors.yml
  title: ''
  type: x-errors
  url: errors/texas-a-m-university-errors.yml
- group: design
  href: https://artifacts.apis.io/texas-a-m-university/conformance/texas-a-m-university-domain-standards.yml
  title: ''
  type: x-conformance
  url: conformance/texas-a-m-university-domain-standards.yml
- group: commercial
  href: https://artifacts.apis.io/texas-a-m-university/terms/texas-a-m-university-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/texas-a-m-university-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/texas-a-m-university/privacy/texas-a-m-university-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/texas-a-m-university-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/texas-a-m-university/eligibility/texas-a-m-university-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/texas-a-m-university-eligibility.yml
created: '2026-06-03'
description: 'Texas A&M University is a public land-grant research university in College Station, Texas, the flagship of the Texas A&M University System, and ranked #154 in the QS World University Rankings 2025. Unlike most institutions in this cohort it is not a pure buyer: several of the surfaces recorded here are Texas A&M''s own engineering on Texas A&M''s own hosts, and each one below was fetched and given a status code before it was written down. The genuinely institution-operated tier is four contracts wide. Texas A&M GeoServices (geoservices.tamu.edu) publishes a documented, free, self-service geocoding and address normalisation API at version 5.0.0 that returns up to 172 output fields — a research product of the university''s geospatial group and the strongest institution-authored API in the higher-education catalog. The Aggie Map application backend (api.aggiemap.tamu.edu) serves campus dining locations with live open/closed state as GeoJSON, and a companion feed on geoservices.tamu.edu
  serves live shared-micromobility vehicle positions; both are undocumented, unauthenticated backends rather than offered products, and are recorded as such. Texas A&M IT runs a public Esri ArcGIS Server (gis.it.tamu.edu, mirrored at gis.tamu.edu) whose services directory answers anonymously across seven folders of campus base maps, construction, transit and event-flow layers. Two further institution-operated surfaces are protocol surfaces rather than REST APIs. The university''s Shibboleth Identity Provider publishes SAML 2.0 metadata unauthenticated from idp.tamu.edu and is registered in InCommon as urn:mace:incommon:tamu.edu, which carries it into eduGAIN — the surface class this cohort was most completely missing. The OAKTrust institutional repository exposes a working OAI-PMH 2.0 endpoint whose Identify response names Texas A&M Libraries'' own help desk and no vendor at all, which is rare in this cohort. Against that, the enterprise tier is closed. The Texas A&M University System API
  Developer Portal (api-doc.sea.system.tamus.edu) is live but renders nothing without a sponsored System account; the UIN Services API is documented in prose and gated behind subscription approval by the System Enterprise Applications DevOps group, so no base URL and no specification is published. There is no open-data portal — data.tamu.edu resolves in DNS but every HTTPS connection times out — no llms.txt, and no student-facing course or registrar API. The course catalog is a Leepfrog CourseLeaf tenancy and the LMS is an Instructure Canvas tenancy; both are real relationships and neither is Texas A&M''s contract. Texas A&M Libraries holds DOI prefix 10.21423 as a registrant at both DataCite and Crossref, and the university carries ROR id 01f5ytq51.'
examples:
- key_count: 2
  name: Texas A&M University Arcgis Services Catalog Example
  slug: texas-a-m-university-arcgis-services-catalog-example
- key_count: 3
  name: Texas A&M University Dining Locations Geojson Example
  slug: texas-a-m-university-dining-locations-geojson-example
- key_count: 2
  name: Texas A&M University Geocode Apikeymissing Example
  slug: texas-a-m-university-geocode-apikeymissing-example
- key_count: 3
  name: Texas A&M University Micromobility Vehicles Geojson Example
  slug: texas-a-m-university-micromobility-vehicles-geojson-example
finops:
- has_sources: true
  method: derived
  name: Texas A&M University Finops
  primary_unit: ''
  service_category: Education
  slug: texas-a-m-university-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/texas-a-m-university.png
json_schemas:
- name: Texas A&M Aggie Map Dining Location
  property_count: 2
  slug: texas-a-m-university-dining-location
- name: Texas A&M Campus Micromobility Vehicle Positions
  property_count: 2
  slug: texas-a-m-university-micromobility-vehicles
jsonld:
- class_count: 11
  name: Texas A M University Context
  property_count: 0
  slug: texas-a-m-university-context
layout: provider
modified: '2026-09-01'
name: Texas A&M University
nav: Providers
network: true
overview: 'Texas A&M University publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Dining API, Federation API, Geocoding API, and 10 more. Tagged areas include University, Higher Education, Education, United States, and Texas.


  The Texas A&M University catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Texas A&M University''s developer surface includes documentation, API reference, support, GitHub presence, and 26 more developer resources.'
plans:
- name: Texas A&M University Plans Pricing
  plan_count: 2
  slug: texas-a-m-university-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 1
  name: Texas A&M University Rate Limits
  slug: texas-a-m-university-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Texas A&M University API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: texas-a-m-university-rules
score:
  band: developing
  composite: 43.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.04
      facet: regulatory
      mean: 18.4
      score: 32.0
      weight: 0.15
    base: 41.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.8
  coverage:
    artifact_dirs: 25
    catalog_earned: 54.0
    catalog_earned_first_party: 0.0
    catalog_gap: 61.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 13.6
    contract_quality: 61.8
    developer_ergonomics: 37.2
    discoverability: 62.5
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.8
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 4
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/texas-a-m-university/texas-a-m-university-2026-06-20T195203.png
security:
- kind: authentication
  name: Texas A&M University Authentication
  slug: texas-a-m-university-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Texas A&M University Domain Security
  slug: texas-a-m-university-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Texas A&M University Vulnerability Disclosure
  slug: texas-a-m-university-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: texas-a-m-university
tags:
- University
- Higher Education
- Education
- United States
- Texas
- Public Research University
- Land Grant
- Research
- Research Data
- Research Repository
- Identity Federation
- Geospatial
- Geocoding
- Open Data
- Library
- Course Catalog
- Campus Life
- Research Computing
website: https://www.tamu.edu
---
