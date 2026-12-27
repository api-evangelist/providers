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
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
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
  score: 27.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Wageningen University & Research Agentic Access
  operation_count: 37
  slug: wageningen-university-research-agentic-access
  summary_line: 37 operations
api_count: 2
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
- description: 'Institutional research portal and CRIS for WUR publications, projects, datasets and researcher profiles, running on Elsevier Pure. Listed as a tenant surface because it is a genuine WUR institutional '
  name: WUR Research Portal (Elsevier Pure tenancy)
  slug: wageningen-research-portal-pure
- baseURL: https://library.wur.nl
  baseurl_source: declared
  description: The six OAI-PMH 2.0 verbs, all served from the single /oai route.
  name: Wageningen University & Research OAI PMH API
  slug: wageningen-university-research-oai-pmh-api
- baseURL: https://agrodatacube.wur.nl/api/v1/rest
  baseurl_source: declared
  description: The Retrieve API from Wageningen University & Research, for retrieve.
  name: Wageningen University & Research Retrieve API
  slug: wageningen-university-research-retrieve-api
- baseURL: https://agrodatacube.wur.nl/api/v1/rest
  baseurl_source: declared
  description: The Return API from Wageningen University & Research, for return.
  name: Wageningen University & Research Return API
  slug: wageningen-university-research-return-api
artifact_total: 28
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
- group: agent
  href: https://artifacts.apis.io/wageningen-university-research/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/wageningen-university-research/rules/wageningen-university-research-rules.yml
  title: ''
  type: Spectral
  url: rules/wageningen-university-research-rules.yml
- group: design
  href: https://artifacts.apis.io/wageningen-university-research/rules/wageningen-university-research-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/wageningen-university-research-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/wageningen-university-research/json-ld/wageningen-university-research-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wageningen-university-research-context.jsonld
- group: design
  href: https://artifacts.apis.io/wageningen-university-research/vocabulary/wageningen-university-research-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wageningen-university-research-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/wageningen-university-research/data-model/wageningen-university-research-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wageningen-university-research-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://www.wur.nl/sites/default/files/2025-11/2021-WUR-Information-Security-policy.pdf
- group: design
  href: https://artifacts.apis.io/wageningen-university-research/errors/wageningen-university-research-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wageningen-university-research-problem-types.yml
- group: auth
  href: https://artifacts.apis.io/wageningen-university-research/well-known/wageningen-university-research-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wageningen-university-research-security.txt
- group: agent
  href: https://artifacts.apis.io/wageningen-university-research/well-known/wageningen-university-research-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wageningen-university-research-well-known.yml
- group: other
  href: https://artifacts.apis.io/wageningen-university-research/hosts/wageningen-university-research-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wageningen-university-research-hosts.yml
- group: other
  href: https://artifacts.apis.io/wageningen-university-research/vendors/wageningen-university-research-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wageningen-university-research-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.wur.nl/esc
- group: start
  title: ''
  type: SignUp
  url: https://www.wur.nl/en/news-insights/activities-at-wur/register-dies-natalis
- group: other
  href: https://artifacts.apis.io/wageningen-university-research/capabilities/wageningen-university-research-capability-edges.yml
  title: Wageningen University & Research Business Capability Map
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
coverage:
  checked: '2026-12-12'
  detail: OpenAPI endpoints on known API hosts returned 404, so no spec is available.
  evidence:
  - status: 404
    url: https://agrodatacube.wur.nl/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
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
- name: FeatureCollection
  property_count: 2
  slug: wageningen-university-research-feature-collection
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
overview: 'Wageningen University & Research publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Altitude API, KPI API, Raster API, and 5 more. Tagged areas include Education, Higher Education, University, Research, and Research Data.


  The Wageningen University & Research catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Wageningen University & Research''s developer surface includes support, signup flow, API reference, GitHub presence, authentication, and 34 more developer resources.'
plans:
- name: Wageningen University & Research Plans Pricing
  plan_count: 2
  slug: wageningen-university-research-plans-pricing
random_paper: 36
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
  composite: 52.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.5
      facet: regulatory
      mean: 18.4
      score: 41.7
      weight: 0.15
    base: 49.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.69
  coverage:
    artifact_dirs: 40
    catalog_earned: 57.2
    catalog_earned_first_party: 0.0
    catalog_gap: 57.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 41.7
    contract_quality: 65.5
    developer_ergonomics: 48.1
    discoverability: 67.9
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
  previous_composite: 52.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 37.5
      total: 8
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 41.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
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
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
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
