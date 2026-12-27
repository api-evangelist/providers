---
access_model:
  confidence: high
  label: Free
  onboarding: unknown
  pricing: free
  public: true
  source:
  - plans
  - probed
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    pagination_ratio: paginated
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
  score: 30.5
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: A SAML 2.0 identity provider serving live machine-readable metadata, with Redirect/SSO, POST/SSO, POST-SimpleSign/SSO, POST/SLO and SOAP/Redirect/SLO bindings and a signing certificate rotated 2026-05
  name: University of Oxford Shibboleth Identity Provider
  slug: shibboleth-idp
- description: 'The public WordPress REST API (wp-json) of the University of Oxford website at lifelong-learning.ox.ac.uk: the route index of the site''s content management system, catalogued as one site surface rathe'
  name: University of Oxford Website (WordPress REST)
  slug: lifelong-learning-ox-ac-uk-website-wordpress-rest
- description: Oxford's research data portal runs on Figshare under an Oxford-owned hostname. The data, the DOI prefix and the collection are Oxford's; the contract, the API and the engineering are Figshare's. No Fi
  name: Sustainable Digital Scholarship research data portal (Figshare tenancy)
  slug: sds-figshare-tenancy
- description: 'The Bodleian Libraries'' discovery layer is Ex Libris Primo VE. Any Primo or Alma REST API reachable under this tenancy is Ex Libris''s contract governing Oxford''s holdings, not an Oxford API. Recorded '
  name: SOLO library discovery (Ex Libris Primo VE tenancy)
  slug: solo-primo-tenancy
- description: Oxford's virtual learning environment, replacing the retired WebLearn Sakai service. The Canvas LMS REST API and Canvas's LTI and Caliper conformance belong to Instructure. The Canvas REST API is live
  name: Oxford Canvas VLE (Instructure tenancy)
  slug: canvas-tenancy
- description: Vacancies were once part of Oxford's own open-data programme; they are now a CoreHR application reached through an Oxford vanity hostname. The redirect target leaves the ox.ac.uk domain entirely, whic
  name: Oxford recruitment (CoreHR tenancy)
  slug: recruit-corehr-tenancy
- baseURL: https://ora.ox.ac.uk/oai2
  baseurl_source: declared
  conformant_ops: 0
  description: IIIF Image, Presentation and Change Discovery endpoints.
  name: University of Oxford IIIF API
  slug: university-of-oxford-iiif-api
- baseURL: https://ora.ox.ac.uk/oai2
  baseurl_source: declared
  description: Search and retrieval of ORA repository records.
  name: University of Oxford Repository API
  slug: university-of-oxford-repository-api
artifact_total: 25
common:
- group: company
  title: ''
  type: Blog
  url: https://www.ox.ac.uk/news
- group: company
  title: ''
  type: Website
  url: https://www.ox.ac.uk/
- group: docs
  title: ''
  type: Documentation
  url: https://ora.ox.ac.uk/api
- group: docs
  title: ''
  type: APIReference
  url: https://iiif.bodleian.ox.ac.uk/
- group: other
  title: ''
  type: ResearchRepository
  url: https://ora.ox.ac.uk/
- group: build
  title: ''
  type: LibraryCatalog
  url: https://solo.bodleian.ox.ac.uk/
- group: other
  title: ''
  type: IdentityFederation
  url: https://idp.shibboleth.ox.ac.uk/idp/shibboleth
- group: other
  title: ''
  type: ResearchComputing
  url: https://arc-user-guide.readthedocs.io/en/latest/
- group: learn
  title: ''
  type: CourseCatalog
  url: https://lifelong-learning.ox.ac.uk/
- group: other
  title: ''
  type: OpenData
  url: https://data.mrc.ox.ac.uk/
- group: other
  title: ''
  type: AIPolicy
  url: https://libguides.bodleian.ox.ac.uk/using-ai-to-support-academic-work/university-policies
- group: build
  title: ''
  type: AITooling
  url: https://libguides.bodleian.ox.ac.uk/using-ai-to-support-academic-work
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ox-it
- group: build
  title: ''
  type: GitHub
  url: https://github.com/OxfordRSE
- group: operate
  title: ''
  type: Status
  url: https://status.it.ox.ac.uk/
- group: operate
  title: ''
  type: Support
  url: https://ora.ox.ac.uk/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ora.ox.ac.uk/terms_of_use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://glam.web.ox.ac.uk/privacy-policy-ora
- group: other
  title: ''
  type: Policies
  url: https://ora.ox.ac.uk/policies
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/university-of-oxford/
- group: company
  title: ''
  type: Blog
  url: https://blog.oxrse.uk/
- group: docs
  href: https://artifacts.apis.io/university-of-oxford/openapi/_original/university-of-oxford-ora-search-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/university-of-oxford-ora-search-openapi.yml
- group: docs
  href: https://artifacts.apis.io/university-of-oxford/openapi/_original/university-of-oxford-ora-oai-pmh-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/university-of-oxford-ora-oai-pmh-openapi.yml
- group: docs
  href: https://artifacts.apis.io/university-of-oxford/openapi/_original/university-of-oxford-bodleian-iiif-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/university-of-oxford-bodleian-iiif-openapi.yml
- group: docs
  href: https://artifacts.apis.io/university-of-oxford/openapi/_original/university-of-oxford-oxford-text-archive-oai-pmh-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/university-of-oxford-oxford-text-archive-oai-pmh-openapi.yml
- group: docs
  href: https://artifacts.apis.io/university-of-oxford/json-schema/university-of-oxford-ora-search-response-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/university-of-oxford-ora-search-response-schema.json
- group: docs
  href: https://artifacts.apis.io/university-of-oxford/json-schema/university-of-oxford-ora-object-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/university-of-oxford-ora-object-schema.json
- group: docs
  href: https://artifacts.apis.io/university-of-oxford/json-schema/university-of-oxford-bodleian-iiif-image-info-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/university-of-oxford-bodleian-iiif-image-info-schema.json
- group: build
  href: https://artifacts.apis.io/university-of-oxford/examples/index.yml
  title: ''
  type: Examples
  url: examples/index.yml
- group: design
  href: https://artifacts.apis.io/university-of-oxford/rules/university-of-oxford-rules.yml
  title: ''
  type: Rules
  url: rules/university-of-oxford-rules.yml
- group: design
  href: https://artifacts.apis.io/university-of-oxford/vocabulary/university-of-oxford-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/university-of-oxford-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/university-of-oxford/authentication/university-of-oxford-authentication.yml
  title: ''
  type: Authentication
  url: authentication/university-of-oxford-authentication.yml
- group: auth
  href: https://artifacts.apis.io/university-of-oxford/scopes/university-of-oxford-scopes.yml
  title: ''
  type: Scopes
  url: scopes/university-of-oxford-scopes.yml
- group: design
  href: https://artifacts.apis.io/university-of-oxford/errors/university-of-oxford-errors.yml
  title: ''
  type: Errors
  url: errors/university-of-oxford-errors.yml
- group: design
  href: https://artifacts.apis.io/university-of-oxford/conformance/university-of-oxford-domain-standards.yml
  title: ''
  type: Conformance
  url: conformance/university-of-oxford-domain-standards.yml
- group: design
  href: https://artifacts.apis.io/university-of-oxford/lifecycle/university-of-oxford-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/university-of-oxford-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/university-of-oxford/security/university-of-oxford-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/university-of-oxford-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-oxford/plans/university-of-oxford-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/university-of-oxford-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/university-of-oxford/rate-limits/university-of-oxford-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/university-of-oxford-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-oxford/finops/university-of-oxford-finops.yml
  title: ''
  type: FinOps
  url: finops/university-of-oxford-finops.yml
- group: design
  href: https://artifacts.apis.io/university-of-oxford/json-ld/university-of-oxford-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/university-of-oxford-context.jsonld
- group: other
  href: https://artifacts.apis.io/university-of-oxford/review.yml
  title: ''
  type: Review
  url: review.yml
- group: company
  href: https://artifacts.apis.io/university-of-oxford/blogs/blogs.json
  title: ''
  type: Blogs
  url: blogs/blogs.json
- group: commercial
  href: https://artifacts.apis.io/university-of-oxford/terms/university-of-oxford-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/university-of-oxford-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/university-of-oxford/privacy/university-of-oxford-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/university-of-oxford-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/university-of-oxford/eligibility/university-of-oxford-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/university-of-oxford-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-oxford/data-license/university-of-oxford-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/university-of-oxford-data-license.yml
created: '2026-06-03'
description: 'The University of Oxford is a collegiate public research university in Oxford, United Kingdom, and a Russell Group member. It operates no central developer programme, no API portal, no developer account and no authenticated API of any kind — and the one it used to run, the Open Data Service at data.ox.ac.uk with OxPoints linked data, places, courses and vacancies over REST and SPARQL, was decommissioned without a successor; that domain and the Mobile Oxford API host no longer resolve. What Oxford does operate, entirely inside its library and research-infrastructure estate, is more substantial than that absence suggests: the Bodleian Libraries run a conformant IIIF stack at iiif.bodleian.ox.ac.uk (Image API 2.1 level 2, Presentation API 2.1 and a Change Discovery 1.0 activity stream over 21,843 items), two independent OAI-PMH data providers (ORA and the Oxford Text Archive), an undocumented but live JSON search API over the institutional repository, and a Shibboleth identity
  provider registered in the UK Access Management Federation and eduGAIN alongside 35 federated service providers across central IT, departments and colleges. Four of the twelve education-regime domain standards are evidenced directly in what those endpoints return: OAI-PMH, DataCite, ORCID and SAML/Shibboleth. Set against that, four significant surfaces carrying Oxford''s name are vendor contracts running under a tenancy and are recorded here as such rather than credited to the University: the Sustainable Digital Scholarship research data portal at portal.sds.ox.ac.uk is Figshare, SOLO is Ex Libris Primo VE, the VLE is Instructure Canvas, and recruitment is CoreHR. Nothing Oxford operates is documented with a machine-readable contract; every OpenAPI and schema in this repository was derived by API Evangelist from live responses and is marked as such.'
examples:
- key_count: 6
  name: University of Oxford Bodleian Iiif Activity Stream
  slug: university-of-oxford-bodleian-iiif-activity-stream
- key_count: 6
  name: University of Oxford Bodleian Iiif Collection Top
  slug: university-of-oxford-bodleian-iiif-collection-top
- key_count: 9
  name: University of Oxford Bodleian Iiif Image Info
  slug: university-of-oxford-bodleian-iiif-image-info
- key_count: 16
  name: University of Oxford Bodleian Iiif Manifest
  slug: university-of-oxford-bodleian-iiif-manifest
- key_count: 3
  name: University of Oxford Bodleian Iiif Service Description
  slug: university-of-oxford-bodleian-iiif-service-description
- key_count: 2
  name: University of Oxford Ora Object Response
  slug: university-of-oxford-ora-object-response
- key_count: 4
  name: University of Oxford Ora Search Response
  slug: university-of-oxford-ora-search-response
finops:
- has_sources: true
  method: derived
  name: University of Oxford Finops
  primary_unit: ''
  service_category: Education
  slug: university-of-oxford-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/university-of-oxford.png
json_schemas:
- name: Digital Bodleian IIIF Image Information
  property_count: 9
  slug: university-of-oxford-bodleian-iiif-image-info
- name: ORA Object Response
  property_count: 2
  slug: university-of-oxford-ora-object
- name: ORA Search Response
  property_count: 4
  slug: university-of-oxford-ora-search-response
jsonld:
- class_count: 14
  name: University Of Oxford Context
  property_count: 5
  slug: university-of-oxford-context
layout: provider
modified: '2026-10-06'
name: University of Oxford
nav: Providers
network: true
overview: 'University of Oxford publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including IIIF API, Repository API, and 6 more. Tagged areas include University, Higher Education, Education, Research, and United Kingdom.


  The University of Oxford catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  University of Oxford''s developer surface includes engineering blog, documentation, API reference, GitHub presence, status page, support, code examples, and 40 more developer resources.'
plans:
- name: University of Oxford Plans Pricing
  plan_count: 2
  slug: university-of-oxford-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 4
  name: University of Oxford Rate Limits
  slug: university-of-oxford-rate-limits
rules:
- authorship: generated
  effective_rule_count: 19
  extends: []
  name: University of Oxford API Rules
  rule_count: 19
  severity_counts:
    error: 17
    hint: 0
    info: 0
    warn: 2
  slug: university-of-oxford-rules
score:
  band: thin
  composite: 34.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 18.4
      score: 19.8
      weight: 0.15
    base: 33.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.07
  coverage:
    artifact_dirs: 26
    catalog_earned: 67.0
    catalog_earned_first_party: 17.0
    catalog_gap: 48.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.7
    contract_quality: 27.1
    developer_ergonomics: 34.9
    discoverability: 62.5
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 34.1
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 2
      marker_coverage: 100.0
      total: 2
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/university-of-oxford/university-of-oxford-2026-06-20T200220.png
security:
- kind: authentication
  name: University of Oxford Authentication
  slug: university-of-oxford-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: University of Oxford Domain Security
  slug: university-of-oxford-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: university-of-oxford
tags:
- University
- Higher Education
- Education
- Research
- United Kingdom
- Russell Group
- Research Repository
- Library
- Digital Collections
- IIIF
- OAI-PMH
- Identity Federation
- Open Access
- Research Computing
website: https://www.ox.ac.uk/
---
