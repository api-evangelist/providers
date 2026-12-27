---
access_model:
  confidence: high
  label: Free, but API-key issuance requires an Aalto account
  onboarding: unknown
  pricing: free
  public: true
  source:
  - probed
  - documentation
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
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
    pagination_ratio: false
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
  score: 31.6
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: Aalto's own Red Hat 3scale API gateway, the front door to every institution-operated API at Aalto. Five API products are documented on the portal; the underlying ActiveDocs index is public and lists f
  name: Aalto API Gateway
  slug: api-gateway
- description: 'The Oodi-sourced course API, still published on the portal and explicitly marked deprecated: "This API source is OODI and should not be used." Swagger 2.0, two paths, superseded by the SISU Course API'
  name: Aalto Open API — Course API (Oodi, deprecated)
  slug: course-oodi-deprecated
- description: 'Aalto''s institutional repository of theses, articles and conference publications, running Aalto-hosted DSpace 9.2 on aaltodoc.aalto.fi. Both read surfaces are fully anonymous and were verified live: a'
  name: Aaltodoc Repository — OAI-PMH and DSpace REST
  slug: aaltodoc
- description: Aalto's own Shibboleth SAML 2.0 identity provider, entityID https://idp.aalto.fi/idp/shibboleth, scope aalto.fi, registration authority http://www.aalto.fi registered 2019-04-15. The metadata is publi
  name: Aalto Shibboleth Identity Provider (Haka / eduGAIN)
  slug: identity-federation
- description: Aalto's open data published as Linked Data — courses, people, publications, places, projects, organisation and events — under data.aalto.fi URIs. The landing page and dataset descriptions are on Aalto
  name: Linked Open Aalto Data (SPARQL)
  slug: linked-open-data
- description: 'Aalto''s research information system is Elsevier Pure, deployed as Acris at acris.aalto.fi with the Pure Portal at research.aalto.fi. The data and the DOIs are Aalto''s; the contract is Elsevier''s. The '
  name: Acris — Aalto Current Research Information System (Elsevier Pure)
  slug: acris-pure
- description: Library discovery and the library management system are Ex Libris products under Aalto tenancies — primo.aalto.fi resolves to the Primo NDE interface with view 358AALTO_INST:MAIN, and aalto.alma.exlib
  name: Aalto Learning Centre discovery (Ex Libris Primo / Alma, Finna)
  slug: library-discovery
- description: sisu.aalto.fi is Aalto's deployment of SISU, the student information system built by Funidata, a company jointly owned by Finnish universities. It is the system of record behind the SISU Course API on
  name: SISU student information system (Funidata)
  slug: sisu-sis
- baseURL: https://3scale.apps.ocp4.aalto.fi
  baseurl_source: declared
  description: Aalto Building related data
  name: Aalto University Buildings API
  slug: aalto-buildings-api
- baseURL: https://3scale.apps.ocp4.aalto.fi
  baseurl_source: declared
  description: The Groups API from Aalto University — 1 operation(s) for groups.
  name: Aalto University Groups API
  slug: aalto-groups-api
- baseURL: https://3scale.apps.ocp4.aalto.fi
  baseurl_source: declared
  description: The Organisational Data API from Aalto University — 2 operation(s) for organisational data.
  name: Aalto University Organisational Data API
  slug: aalto-organisational-data-api
- baseURL: https://3scale.apps.ocp4.aalto.fi
  baseurl_source: declared
  description: The Profiles API from Aalto University — 1 operation(s) for profiles.
  name: Aalto University Profiles API
  slug: aalto-profiles-api
- baseURL: https://3scale.apps.ocp4.aalto.fi
  baseurl_source: declared
  description: The Projects API from Aalto University — 1 operation(s) for projects.
  name: Aalto University Projects API
  slug: aalto-projects-api
- baseURL: https://3scale.apps.ocp4.aalto.fi
  baseurl_source: declared
  description: The research-outputs API from Aalto University — 3 operation(s) for research-outputs.
  name: Aalto University Research Outputs API
  slug: aalto-research-outputs-api
- baseURL: https://3scale.apps.ocp4.aalto.fi
  baseurl_source: declared
  description: The research-outputs-enhanced API from Aalto University — 1 operation(s) for research-outputs-enhanced.
  name: Aalto University Research Outputs Enhanced API
  slug: aalto-research-outputs-enhanced-api
- baseURL: https://3scale.apps.ocp4.aalto.fi
  baseurl_source: declared
  description: Room reservations.
  name: Aalto University Reservations API
  slug: aalto-reservations-api
- baseURL: https://3scale.apps.ocp4.aalto.fi
  baseurl_source: declared
  description: The CourseUnitRealisations (Deprecated) API from Aalto University — 2 operation(s) for courseunitrealisations (deprecated).
  name: Aalto University CourseUnitRealisations (Deprecated) API
  slug: aalto-courseunitrealisations-deprecated-api
- baseURL: https://3scale.apps.ocp4.aalto.fi
  baseurl_source: declared
  description: The Cost Centers API from Aalto University — 1 operation(s) for cost centers.
  name: Aalto University Cost Centers API
  slug: aalto-cost-centers-api
artifact_total: 27
common:
- group: company
  title: ''
  type: Blog
  url: https://www.aalto.fi/en/news
- group: company
  title: ''
  type: BlogRSS
  url: https://www.aalto.fi/en/news/feed?redirectFrom=news%2Ffeed%2F
- group: other
  href: https://artifacts.apis.io/aalto/capabilities/aalto-capability-edges.yml
  title: Aalto University Business Capability Map
  type: CapabilityMap
  url: capabilities/aalto-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.aalto.fi/en
- group: docs
  title: ''
  type: Documentation
  url: https://www.aalto.fi/en/services/api-gateway-application-programming-interface
- group: docs
  title: ''
  type: APIReference
  url: https://3scale.apps.ocp4.aalto.fi/docs
- group: start
  title: ''
  type: Portal
  url: https://3scale.apps.ocp4.aalto.fi/
- group: start
  title: ''
  type: Signup
  url: https://apiportal.aalto.fi/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aalto.fi/en/aalto-handbook/privacy-notice-for-aaltofi
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AaltoSciComp
- group: build
  title: ''
  type: SourceCode
  url: https://version.aalto.fi/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/aalto-university/
- group: other
  title: ''
  type: OpenData
  url: https://data.aalto.fi/
- group: other
  title: ''
  type: ResearchRepository
  url: https://aaltodoc.aalto.fi/
- group: build
  title: ''
  type: LibraryCatalog
  url: https://primo.aalto.fi/
- group: learn
  title: ''
  type: CourseCatalog
  url: https://sisu.aalto.fi/student/search/main
- group: other
  title: ''
  type: IdentityFederation
  url: https://idp.aalto.fi/idp/shibboleth
- group: other
  title: ''
  type: ResearchComputing
  url: https://scicomp.aalto.fi/
- group: other
  title: ''
  type: AIPolicy
  url: https://www.aalto.fi/en/services/ai-in-aalto
- group: build
  title: ''
  type: AITooling
  url: https://ai.aalto.fi/
- group: auth
  href: https://artifacts.apis.io/aalto/authentication/aalto-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aalto-authentication.yml
- group: design
  href: https://artifacts.apis.io/aalto/conformance/aalto-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aalto-conformance.yml
- group: design
  href: https://artifacts.apis.io/aalto/errors/aalto-errors.yml
  title: ''
  type: ErrorCatalog
  url: errors/aalto-errors.yml
- group: design
  href: https://artifacts.apis.io/aalto/lifecycle/aalto-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aalto-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/aalto/security/aalto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aalto-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/aalto/plans/aalto-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aalto-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/aalto/rate-limits/aalto-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aalto-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/aalto/finops/aalto-finops.yml
  title: ''
  type: FinOps
  url: finops/aalto-finops.yml
- group: other
  href: https://artifacts.apis.io/aalto/review.yml
  title: ''
  type: Review
  url: review.yml
- group: other
  href: https://artifacts.apis.io/aalto/privacy/aalto-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aalto-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/aalto/ai-preferences/aalto-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aalto-ai-preferences.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/aaltoscicomp/triton-skills
created: '2026-06-03'
description: 'Aalto University is a multidisciplinary public research university in Espoo, Finland, formed in 2010 from the merger of the Helsinki University of Technology, the Helsinki School of Economics and the University of Art and Design Helsinki. Unusually for this cohort, Aalto operates a real institution-owned API program rather than only a set of vendor tenancies: the Aalto API Gateway (Red Hat 3scale, at 3scale.apps.ocp4.aalto.fi) publishes five documented API products — facilities and room reservations, SISU course data, Acris research publications, projects and cost centres, and a deprecated Oodi-sourced course API — and its ActiveDocs index is publicly readable, exposing forty-four Aalto-authored Swagger/OpenAPI documents whose servers all sit under *.api.aalto.fi. Every one of those endpoints is API-key gated and returns 403 to an anonymous caller, so the contracts are public while the data is not. The genuinely anonymous surfaces are elsewhere: the Aaltodoc institutional repository
  (Aalto-hosted DSpace 9.2) serves a live OAI-PMH 2.0 endpoint with sixteen metadata formats and an open REST API, and the Linked Open Aalto Data SPARQL endpoint answers real queries — but only over POST, since GET times out. Aalto also runs its own Shibboleth SAML 2.0 identity provider and is registered in the Haka federation with forty-one entities, which is machine-readable institutional infrastructure that almost no university in this cohort catalogues. Its library discovery, research information system and research portal are vendor tenancies (Ex Libris, Elsevier Pure) and are recorded as relationships, not as Aalto''s engineering.'
finops:
- has_sources: true
  method: generated
  name: Aalto University Finops
  primary_unit: ''
  service_category: Education
  slug: aalto-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aalto.png
json_schemas:
- name: Sisu API (replaces /oodiapi) — component schemas
  property_count: 0
  slug: aalto-course-sisu-api
- name: Aalto facilities api — component schemas
  property_count: 0
  slug: aalto-facilities-api
jsonld:
- class_count: 20
  name: Aalto Context
  property_count: 7
  slug: aalto-context
layout: provider
modified: '2026-10-06'
name: Aalto University
nav: Providers
network: true
overview: 'Aalto University publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Buildings API, Groups API, Organisational Data API, and 15 more. Tagged areas include University, Higher Education, Education, Finland, and Europe.


  The Aalto University catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Aalto University''s developer surface includes engineering blog, documentation, API reference, developer portal, signup flow, authentication, and 26 more developer resources.'
plans:
- name: Aalto University Plans Pricing
  plan_count: 2
  slug: aalto-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 1
  name: Aalto University Rate Limits
  slug: aalto-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Aalto University API Rules
  rule_count: 50
  severity_counts:
    error: 36
    hint: 0
    info: 6
    warn: 8
  slug: aalto-rules
score:
  band: thin
  composite: 38.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.34
      facet: regulatory
      mean: 18.4
      score: 16.1
      weight: 0.15
    base: 38.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.18
  coverage:
    artifact_dirs: 23
    catalog_earned: 55.5
    catalog_earned_first_party: 0.0
    catalog_gap: 59.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 13.6
    contract_quality: 60.7
    developer_ergonomics: 45.8
    discoverability: 53.6
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - finland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 38.2
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 10.0
      total: 10
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/aalto/aalto-2026-06-20T162945.png
security:
- kind: authentication
  name: Aalto University Authentication
  slug: aalto-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Aalto University Domain Security
  slug: aalto-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aalto
tags:
- University
- Higher Education
- Education
- Finland
- Europe
- Public Research University
- Research
- Research Data
- Open Data
- Linked Data
- Course Catalog
- Identity Federation
- Research Computing
- Library
- API Gateway
website: https://www.aalto.fi/en
---
