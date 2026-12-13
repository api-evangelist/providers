---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.3
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Wageningen University & Research Agentic Access
  operation_count: 37
  slug: wageningen-university-research-agentic-access
  summary_line: 37 operations
api_count: 3
apis:
- description: API for scientific data about food products, published by Wageningen Food & Biobased Research (WFBR) through WUR's own Azure API Management instance. Provides software services and algorithms returnin
  name: WFBR Food API
  slug: wfbr-food-api
- baseURL: https://agrodatacube.wur.nl/api/v2/rest
  baseurl_source: declared
  description: The Altitude API from AgroDataCube v2, operated by Wageningen Environmental Research — 1 operation for altitude zonal statistics.
  name: Wageningen University & Research Altitude API
  slug: wageningen-university-research-altitude-api
- baseURL: https://agrodatacube.wur.nl/api/v2/rest
  baseurl_source: declared
  description: The KPI API from AgroDataCube v2, operated by Wageningen Environmental Research — 2 operations for crop-rotation and greenness indicators.
  name: Wageningen University & Research KPI API
  slug: wageningen-university-research-kpi-api
- baseURL: https://agrodatacube.wur.nl/api/v2/rest
  baseurl_source: declared
  description: The Raster API from AgroDataCube v2, operated by Wageningen Environmental Research — 4 operations returning GeoTIFF altitude and NDVI imagery.
  name: Wageningen University & Research Raster API
  slug: wageningen-university-research-raster-api
- baseURL: https://agrodatacube.wur.nl/api/v1/rest
  baseurl_source: contract
  description: The Retrieve API from AgroDataCube v2, operated by Wageningen Environmental Research — 18 operations over fields, crops, soils, meteo data and code lists.
  name: Wageningen University & Research Retrieve API
  slug: wageningen-university-research-retrieve-api
- baseURL: https://agrodatacube.wur.nl/api/v1/rest
  baseurl_source: contract
  description: The Return API from AgroDataCube v2, operated by Wageningen Environmental Research — 9 operations returning meteo stations, regions, soil types and source information.
  name: Wageningen University & Research Return API
  slug: wageningen-university-research-return-api
- description: 'Institutional research portal and CRIS for WUR publications, projects, datasets and researcher profiles, running on Elsevier Pure. Listed as a tenant surface because it is a genuine WUR institutional '
  name: WUR Research Portal (Elsevier Pure tenancy)
  slug: wageningen-research-portal-pure
- baseURL: https://library.wur.nl
  baseurl_source: declared
  description: The six OAI-PMH 2.0 verbs, all served from the single /oai route.
  name: Wageningen University & Research OAI PMH API
  slug: wageningen-university-research-oai-pmh-api
artifact_total: 27
collections:
- collection_type: open
  name: AgroDataCube API v2 Altitude API
  slug: open-wageningen-university-research-altitude-api
- collection_type: open
  name: AgroDataCube API v2 KPI API
  slug: open-wageningen-university-research-kpi-api
- collection_type: open
  name: AgroDataCube API v2 Raster API
  slug: open-wageningen-university-research-raster-api
- collection_type: open
  name: AgroDataCube API v2 Retrieve API
  slug: open-wageningen-university-research-retrieve-api
- collection_type: open
  name: AgroDataCube API v2 Return API
  slug: open-wageningen-university-research-return-api
common:
- group: other
  href: https://artifacts.apis.io/wageningen-university-research/capabilities/wageningen-university-research-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/wageningen-university-research-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.wur.nl/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://euw-apim-fism-001-p.developer.azure-api.net/
- group: docs
  title: ''
  type: APIReference
  url: https://documenter.getpostman.com/view/3284162/TVeqd7aa
- group: commercial
  title: ''
  type: TermsOfService
  url: https://euw-apim-fism-001-p.developer.azure-api.net/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wur.nl/en/about-wur/organisation-profile/privacy-cookie-statement-wur
- group: other
  title: ''
  type: OpenData
  url: https://opengeodata.wmr.wur.nl/
- group: other
  title: ''
  type: ResearchRepository
  url: https://research.wur.nl/
- group: build
  title: ''
  type: LibraryCatalog
  url: https://www.wur.nl/en/library
- group: other
  title: ''
  type: IdentityFederation
  url: https://metadata.surfconext.nl/idps-metadata.xml
- group: build
  title: ''
  type: GitHub
  url: https://github.com/WUR-AI
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/wageningen-university/
- group: design
  href: https://artifacts.apis.io/wageningen-university-research/conformance/wageningen-university-research-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wageningen-university-research-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wageningen-university-research/agentic-access/wageningen-university-research-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wageningen-university-research-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/wageningen-university-research/security/wageningen-university-research-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wageningen-university-research-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wageningen-university-research/security/wageningen-university-research-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wageningen-university-research-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/wageningen-university-research/authentication/wageningen-university-research-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wageningen-university-research-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/wageningen-university-research/plans/wageningen-university-research-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wageningen-university-research-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/wageningen-university-research/rate-limits/wageningen-university-research-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wageningen-university-research-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/wageningen-university-research/finops/wageningen-university-research-finops.yml
  title: ''
  type: FinOps
  url: finops/wageningen-university-research-finops.yml
- group: other
  href: https://artifacts.apis.io/wageningen-university-research/review.yml
  title: ''
  type: Review
  url: review.yml
- group: commercial
  href: https://artifacts.apis.io/wageningen-university-research/terms/wageningen-university-research-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wageningen-university-research-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wageningen-university-research/privacy/wageningen-university-research-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wageningen-university-research-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/wageningen-university-research/eligibility/wageningen-university-research-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wageningen-university-research-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/wageningen-university-research/data-license/wageningen-university-research-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/wageningen-university-research-data-license.yml
created: '2026-06-03'
description: 'Wageningen University & Research (WUR) is the Dutch public research university and research foundation for healthy food and the living environment, in Wageningen, Netherlands, and ranked #100 in the QS World University Rankings 2025. Its programmable footprint is real but small, and it sits in the research institutes rather than in a central developer platform: AgroDataCube, run by Wageningen Environmental Research at agrodatacube.wur.nl, is a token-gated REST API over an open agri-food data collection for the Netherlands; the WFBR API Portal, run by Wageningen Food & Biobased Research on its own Azure API Management instance, publishes a Food API behind registration and WUR''s own terms of use; the university library operates a complete, keyless OAI-PMH 2.0 endpoint at library.wur.nl/oai over "Wageningen University & Research Publications", serving Dublin Core, MODS, DIDL and OpenAIRE/DataCite metadata; and Wageningen Marine Research runs an OGC WMS/WFS GeoServer at opengeodata.wmr.wur.nl.
  WUR also operates two SAML identity providers registered in SURFconext and therefore eduGAIN. What WUR does not have is a central API programme: there is no institution-wide developer portal, no course-catalog or registrar API (api.wur.nl and ssc.wur.nl resolve but time out from the public internet), and no published OpenAPI of its own — every OpenAPI in this repository is ours, derived from WUR''s Postman collections and from live probes. The Research Portal at research.wur.nl is an Elsevier Pure tenancy: WUR''s data and DOIs, Elsevier''s contract, and it is recorded here as a tenant relationship rather than credited to WUR as engineering.'
examples:
- key_count: 2
  name: Wageningen University & Research Cropcodes Example
  slug: wageningen-university-research-cropcodes-example
- key_count: 2
  name: Wageningen University & Research Fields Example
  slug: wageningen-university-research-fields-example
finops:
- has_sources: true
  method: generated
  name: Wageningen University & Research Finops
  primary_unit: ''
  service_category: Education
  slug: wageningen-university-research-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wageningen-university-research.png
json_schemas:
- name: AgroDataCube Field FeatureCollection
  property_count: 2
  slug: wageningen-university-research-field
json_structures:
- name: Wageningen University & Research Field Structure
  property_count: 7
  slug: wageningen-university-research-field-structure
jsonld:
- class_count: 15
  name: Wageningen University Research Context
  property_count: 2
  slug: wageningen-university-research-context
layout: provider
modified: '2026-08-30'
name: Wageningen University & Research
nav: Providers
network: true
overview: 'Wageningen University & Research publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Altitude API, KPI API, Raster API, and 5 more. Tagged areas include Education, Higher Education, University, Research, and Research Data.


  The Wageningen University & Research catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Wageningen University & Research''s developer surface includes API reference, GitHub presence, authentication, and 22 more developer resources.'
plans:
- name: Wageningen University & Research Plans Pricing
  plan_count: 2
  slug: wageningen-university-research-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 1
  name: Wageningen University & Research Rate Limits
  slug: wageningen-university-research-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Wageningen University & Research — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: wageningen-university-research-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 6
  extends: []
  name: Wageningen University & Research API Rules
  rule_count: 6
  severity_counts:
    error: 2
    hint: 0
    info: 2
    warn: 2
  slug: wageningen-university-research-rules
score:
  band: developing
  composite: 49.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.97
      facet: regulatory
      mean: 18.4
      score: 38.2
      weight: 0.15
    base: 46.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.13
  coverage:
    artifact_dirs: 28
    catalog_earned: 55.7
    catalog_earned_first_party: 0.0
    catalog_gap: 59.4
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.2
  facets:
    access_clarity: 44.7
    contract_governance: 28.0
    contract_quality: 70.8
    developer_ergonomics: 37.2
    discoverability: 62.5
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 16.7
      total: 6
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 38.2
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/wageningen-university-research/wageningen-university-research-2026-06-20T201159.png
security:
- kind: authentication
  name: Wageningen University & Research Authentication
  slug: wageningen-university-research-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Wageningen University & Research Domain Security
  slug: wageningen-university-research-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Wageningen University & Research Vulnerability Disclosure
  slug: wageningen-university-research-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: wageningen-university-research
tags:
- Education
- Higher Education
- University
- Research
- Research Data
- Agriculture
- Agrifood
- Geospatial
- Library
- Open Data
- Identity Federation
- Netherlands
website: https://www.wur.nl/
---
