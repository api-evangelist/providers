---
access_model:
  confidence: medium
  label: Free · no key required on the probed endpoints
  onboarding: unknown
  pricing: free
  public: true
  source:
  - probed
  trial: false
  try_now: true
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
api_count: 6
apis:
- description: 'Docta Complutense is UCM''s open-access institutional repository, migrated in 2023 to DSpace 7 and self-hosted on UCM''s own domain. Probed 2026-08-30: GET https://docta.ucm.es/rest/api returns HTTP 200'
  name: Docta Complutense Repository API (DSpace 7)
  slug: docta-complutense
- description: 'OAI-PMH 2.0 harvesting endpoint for Docta Complutense, on UCM''s own host. Probed 2026-08-30: verb=Identify returns HTTP 200 text/xml with repositoryName "Docta Complutense", repositoryIdentifier docta'
  name: Docta Complutense OAI-PMH Endpoint
  slug: docta-oai-pmh
- description: UCM's institutional single sign-on, registered in eduGAIN through RedIRIS SIR, the Spanish national research and education federation. entityID https://www.rediris.es/sir/ucmidp, role IDPSSODescriptor
  name: UCM SAML 2.0 Identity Provider (RedIRIS SIR / eduGAIN)
  slug: identity-federation
- description: DataStore query API of UniversiDATA, the DKAN open-data platform shared by five Spanish public universities (UAM, UCM, UHU, UVa, URJC) of which UCM is a founding member. Returns the records of a publi
  name: UniversiDATA DataStore API
  slug: universidata-datastore
- description: 'CKAN-compatible metadata API of the UniversiDATA consortium platform, supporting current_package_list_with_resources, package_show and resource_show. Probed 2026-08-30: HTTP 200 application/json retur'
  name: UniversiDATA CKAN Dataset API
  slug: universidata-ckan
- description: 'DCAT catalogue endpoint of UniversiDATA, addressed per participating university by acronym. The UCM catalogue is the only UCM-specific path on this host. Probed 2026-08-30: the previously recorded bas'
  name: UniversiDATA DCAT Catalog API
  slug: universidata-dcat
artifact_total: 11
common:
- group: company
  title: ''
  type: Blog
  url: https://www.ucm.es/news/
- group: company
  title: ''
  type: Website
  url: https://www.ucm.es/
- group: docs
  title: ''
  type: Documentation
  url: https://www.universidata.es/el-api
- group: docs
  title: ''
  type: APIReference
  url: https://docta.ucm.es/rest
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.universidata.es/el-api
- group: other
  title: ''
  type: OpenData
  url: https://www.ucm.es/portaldetransparencia/datos-abiertos
- group: other
  title: ''
  type: ResearchRepository
  url: https://docta.ucm.es/
- group: other
  title: ''
  type: IdentityFederation
  url: https://www.rediris.es/sir/ucmidp
- group: build
  title: ''
  type: LibraryCatalog
  url: https://biblioteca.ucm.es/
- group: other
  title: ''
  type: AIPolicy
  url: https://bouc.ucm.es/pdf/5785.pdf
- group: build
  title: ''
  type: AITooling
  url: https://ssii.ucm.es/herramientas-ia-generativa
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ucm.es/aviso-legal
- group: build
  title: ''
  type: GitHub
  url: https://github.com/UniversidadComplutense
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/universidad-complutense-de-madrid/
- group: design
  href: https://artifacts.apis.io/complutense-university-of-madrid/conformance/complutense-university-of-madrid-conformance.yml
  title: ''
  type: Conformance
  url: conformance/complutense-university-of-madrid-conformance.yml
- group: design
  href: https://artifacts.apis.io/complutense-university-of-madrid/json-ld/complutense-university-of-madrid-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/complutense-university-of-madrid-context.jsonld
- group: auth
  href: https://artifacts.apis.io/complutense-university-of-madrid/security/complutense-university-of-madrid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/complutense-university-of-madrid-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/complutense-university-of-madrid/plans/complutense-university-of-madrid-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/complutense-university-of-madrid-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/complutense-university-of-madrid/rate-limits/complutense-university-of-madrid-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/complutense-university-of-madrid-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/complutense-university-of-madrid/finops/complutense-university-of-madrid-finops.yml
  title: ''
  type: FinOps
  url: finops/complutense-university-of-madrid-finops.yml
- group: other
  href: https://artifacts.apis.io/complutense-university-of-madrid/review.yml
  title: ''
  type: Review
  url: review.yml
- group: commercial
  href: https://artifacts.apis.io/complutense-university-of-madrid/terms/complutense-university-of-madrid-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/complutense-university-of-madrid-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/complutense-university-of-madrid/data-license/complutense-university-of-madrid-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/complutense-university-of-madrid-data-license.yml
created: '2026-06-03'
description: 'Universidad Complutense de Madrid (UCM) is Spain''s largest public research university, founded 1499 and ranked #164 in the QS World University Rankings 2025. UCM operates no central developer portal and publishes no OpenAPI, AsyncAPI or SDK of its own — a re-profile on 2026-08-30 probed every candidate host and found none. What it does operate, verified live, is two things. First, Docta Complutense (docta.ucm.es), its institutional repository, self-hosted on UCM''s own domain running DSpace 7.6.5: the DSpace REST/HAL API answers at /rest/api and an OAI-PMH 2.0 endpoint answers verb=Identify at /rest/oai/request with twelve metadata formats. The repository is UCM''s; the API contract is DSpace''s open-source one and is not saved here. Second, UCM is registered in eduGAIN through the Spanish RedIRIS SIR federation as a SAML 2.0 Identity Provider (entityID https://www.rediris.es/sir/ucmidp, scope ucm.es, Sirtfi asserted) — machine-readable, institution-scoped, but hosted on RedIRIS
  infrastructure, so recorded as a tenant relationship. UCM''s open data is not self-hosted either: it is published through UniversiDATA, a five-university DKAN consortium portal (UAM, UCM, UHU, UVa, URJC) that exposes DataStore, CKAN and DCAT APIs. Thirteen of the portal''s seventy-one datasets are UCM''s — degree programmes, faculties, departments, budgets, mobility and procurement. UCM''s data, the consortium''s platform, so every UniversiDATA surface below is x-operator tenant, not institution. No course/timetable API, no library discovery API, no research-computing or campus-life API was found on any ucm.es host.'
finops:
- has_sources: true
  method: generated
  name: Complutense University of Madrid Finops
  primary_unit: ''
  service_category: Education
  slug: complutense-university-of-madrid-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/complutense-university-of-madrid.png
jsonld:
- class_count: 20
  name: Complutense University Of Madrid Context
  property_count: 0
  slug: complutense-university-of-madrid-context
layout: provider
modified: '2026-10-06'
name: Complutense University of Madrid
nav: Providers
network: true
overview: 'Complutense University of Madrid is listed with 6 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include University, Higher Education, Education, Public Research University, and Spain.


  The Complutense University of Madrid catalog on APIs.io includes 1 JSON-LD context.


  Complutense University of Madrid''s developer surface includes engineering blog, documentation, API reference, GitHub presence, and 19 more developer resources.'
plans:
- name: Complutense University of Madrid Plans Pricing
  plan_count: 2
  slug: complutense-university-of-madrid-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 1
  name: Complutense University of Madrid Rate Limits
  slug: complutense-university-of-madrid-rate-limits
score:
  band: emerging
  composite: 21.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.11
      facet: regulatory
      mean: 18.4
      score: 19.1
      weight: 0.15
    base: 21.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.92
  coverage:
    artifact_dirs: 13
    catalog_earned: 52.0
    catalog_earned_first_party: 0.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 4.5
    contract_quality: 16.8
    developer_ergonomics: 24.4
    discoverability: 71.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - spain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 21.9
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 19.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/complutense-university-of-madrid/complutense-university-of-madrid-2026-06-20T174834.png
security:
- kind: domain-security
  name: Complutense University of Madrid Domain Security
  slug: complutense-university-of-madrid-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: complutense-university-of-madrid
tags:
- University
- Higher Education
- Education
- Public Research University
- Spain
- Madrid
- Open Data
- Research Data
- Institutional Repository
- Identity Federation
- OAI-PMH
- DSpace
- DKAN
website: https://www.ucm.es/
---
