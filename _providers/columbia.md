---
access_model:
  confidence: high
  label: Partly open, mostly affiliation-gated
  onboarding: unknown
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - agentic-access
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: true
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 61.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Columbia University Agentic Access
  operation_count: 0
  slug: columbia-agentic-access
  summary_line: 0 operations
api_count: 10
apis:
- description: 'Columbia University Information Technology operates the university''s own identity infrastructure: a production Shibboleth Identity Provider publishing signed SAML 2.0 metadata anonymously under the In'
  name: Columbia Identity — Shibboleth IdP and CAS
  slug: identity
- description: Columbia University Libraries publishes its full catalogue — bibliographic and holdings records from the integrated library system behind CLIO — as gzipped MARCXML bulk extracts under a CC0 1.0 Public
  name: CLIO Library Catalog Open Data
  slug: clio-opendata
- description: 'The central university service publishing data feeds to software developers in programming-friendly formats such as JSON and XML — the course directory, the CLIO library catalogue and building access '
  name: Columbia Open Data Service
  slug: opendata
- description: 'The public web directory of Columbia University class offerings, browsable by subject, department, semester, instruction method, weekday and start time. Live and fully readable, and HTML only — there '
  name: CU Directory of Classes
  provenance: unpublished
  slug: directory-of-classes
- description: 'Columbia University''s institutional research repository, holding the scholarly output, theses and research data of the university. Unusually for this cohort it is NOT a vendor tenancy: it runs on Hyra'
  name: Columbia Academic Commons
  slug: academic-commons
- description: 'Columbia University Libraries'' digital collections platform and the resolution target for Columbia''s own DOI namespace. Columbia is a registered DataCite repository client (CUL.COLUMBIA, active since '
  name: Digital Library Collections and the 10.7916 DOI namespace
  slug: dlc
- description: The Climate Data Library run by the International Research Institute for Climate and Society and the Lamont-Doherty Earth Observatory, both Columbia University units. A long-running research-computing
  name: IRI/LDEO Climate Data Library
  slug: iri-data-library
- description: Columbia's learning management system. The REST API is live and returns a well-structured JSON 401 to unauthenticated callers, and the LTI 1.3 tool-platform JWKS is publicly readable — the best-formed
  name: CourseWorks (Instructure Canvas)
  slug: courseworks
- description: Columbia's research data platform runs on Redivis as an institution-specific tenancy, and the university has registered two distinct DataCite repository clients against it — CUL.CUIT "Columbia Univers
  name: Columbia University Data Platform (Redivis)
  slug: redivis
- baseURL: https://hours.library.columbia.edu/api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: Library locations and their posted opening hours.
  name: Columbia University Locations API
  slug: columbia-locations-api
artifact_total: 26
common:
- group: design
  href: https://artifacts.apis.io/columbia/rules/columbia-rules.yml
  title: ''
  type: Spectral
  url: rules/columbia-rules.yml
- group: design
  href: https://artifacts.apis.io/columbia/data-model/columbia-data-model.yml
  title: ''
  type: DataModel
  url: data-model/columbia-data-model.yml
- group: design
  href: https://artifacts.apis.io/columbia/errors/columbia-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/columbia-problem-types.yml
- group: auth
  href: https://artifacts.apis.io/columbia/well-known/columbia-columbia-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/columbia-columbia-security.txt
- group: auth
  href: https://artifacts.apis.io/columbia/well-known/columbia-api-redivis-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/columbia-api-redivis-com-security.txt
- group: agent
  href: https://artifacts.apis.io/columbia/well-known/columbia-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/columbia-well-known.yml
- group: other
  href: https://artifacts.apis.io/columbia/hosts/columbia-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/columbia-hosts.yml
- group: build
  href: https://artifacts.apis.io/columbia/integrations/columbia-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/columbia-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/columbia/vendors/columbia-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/columbia-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://neighbors.columbia.edu/news
- group: company
  title: ''
  type: BlogRSS
  url: https://neighbors.columbia.edu/news/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.columbia.edu/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://opendataservice.columbia.edu/
- group: other
  title: ''
  type: OpenData
  url: https://library.columbia.edu/bts/clio-data.html
- group: build
  title: ''
  type: LibraryCatalog
  url: https://library.columbia.edu/
- group: learn
  title: ''
  type: CourseCatalog
  url: https://doc.sis.columbia.edu/
- group: other
  title: ''
  type: IdentityFederation
  url: https://shibboleth.columbia.edu/idp/shibboleth
- group: other
  title: ''
  type: ResearchComputing
  url: https://iridl.ldeo.columbia.edu/
- group: auth
  title: ''
  type: Authentication
  url: https://www.cuit.columbia.edu/web-authentication-federation
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cul
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/columbia-it
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/columbia-university/
- group: docs
  href: https://artifacts.apis.io/columbia/openapi/_ae-authored/columbia-library-hours-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_ae-authored/columbia-library-hours-openapi.yml
- group: docs
  href: https://artifacts.apis.io/columbia/json-schema/columbia-library-hours-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/columbia-library-hours-schema.json
- group: build
  href: https://artifacts.apis.io/columbia/examples/index.yml
  title: ''
  type: Examples
  url: examples/index.yml
- group: design
  href: https://artifacts.apis.io/columbia/rules/columbia-rules.yml
  title: ''
  type: Rules
  url: rules/columbia-rules.yml
- group: design
  href: https://artifacts.apis.io/columbia/vocabulary/columbia-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/columbia-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/columbia/json-ld/columbia-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/columbia-context.jsonld
- group: auth
  href: https://artifacts.apis.io/columbia/authentication/columbia-authentication.yml
  title: ''
  type: Authentication
  url: authentication/columbia-authentication.yml
- group: design
  href: https://artifacts.apis.io/columbia/errors/columbia-errors.yml
  title: ''
  type: Errors
  url: errors/columbia-errors.yml
- group: design
  href: https://artifacts.apis.io/columbia/conformance/columbia-conformance.yml
  title: ''
  type: Conformance
  url: conformance/columbia-conformance.yml
- group: design
  href: https://artifacts.apis.io/columbia/lifecycle/columbia-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/columbia-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/columbia/agentic-access/columbia-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/columbia-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/columbia/security/columbia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/columbia-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/columbia/plans/columbia-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/columbia-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/columbia/rate-limits/columbia-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/columbia-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/columbia/finops/columbia-finops.yml
  title: ''
  type: FinOps
  url: finops/columbia-finops.yml
- group: other
  href: https://artifacts.apis.io/columbia/review.yml
  title: ''
  type: Review
  url: review.yml
created: '2026-06-03'
description: 'Columbia University is a private Ivy League research university in New York City, ranked seventeenth in the QS World University Rankings. Its programmable footprint is small, real, and almost entirely invisible from the outside. Columbia operates exactly one publicly consumable, unauthenticated API of its own: the Columbia University Libraries Hours API at hours.library.columbia.edu, two read operations returning JSON with CORS enabled, built on Columbia''s own openly published Rails codebase and documented by nobody. Alongside it the university runs a production Shibboleth Identity Provider that publishes signed SAML 2.0 metadata under the InCommon entityID urn:mace:incommon:columbia.edu, mints DOIs under its own DataCite prefix 10.7916 across 1.1 million registered identifiers, deposits into Crossref as member 6984, and releases the entire CLIO library catalogue as CC0 MARCXML bulk extracts. That is the whole of it. The Open Data Service that Columbia describes as its developer-facing
  service is gated behind a UNI login, and the IRI/LDEO Climate Data Library now redirects its data paths to a login form. Columbia publishes no OpenAPI, no developer portal reachable without affiliation, no changelog, no llms.txt and no API terms, and it reserves the hostname api.library.columbia.edu while serving nothing but a placeholder there. Most consequentially for machine access, Columbia defends its estate with two different anti-bot products: a Cloudflare managed challenge across the central web estate, and an Anubis proof-of-work challenge in front of the Libraries'' entire discovery layer — the CLIO catalogue, Academic Commons and GeoData — which returns HTTP 200 with a bot-check body and made the institution''s OAI-PMH endpoint unverifiable. Learning management runs on Instructure''s Canvas and the research data platform on Redivis; both are tenant relationships, recorded as such and scored against their vendors.'
examples:
- key_count: 4
  name: Columbia University Crossref Member Example
  slug: columbia-crossref-member-example
- key_count: 1
  name: Columbia University Datacite Client Example
  slug: columbia-datacite-client-example
- key_count: 2
  name: Columbia University Library Hours Error 400 Example
  slug: columbia-library-hours-error-400-example
- key_count: 2
  name: Columbia University Library Hours Error 404 Example
  slug: columbia-library-hours-error-404-example
- key_count: 1
  name: Columbia University Library Hours Location Day Example
  slug: columbia-library-hours-location-day-example
- key_count: 1
  name: Columbia University Library Hours Location Range Example
  slug: columbia-library-hours-location-range-example
- key_count: 1
  name: Columbia University Library Hours Open Now Example
  slug: columbia-library-hours-open-now-example
finops:
- has_sources: true
  method: generated
  name: Columbia University Finops
  primary_unit: ''
  service_category: Education
  slug: columbia-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/columbia.png
json_schemas:
- name: Columbia University Libraries Hours API response schemas
  property_count: 0
  slug: columbia-library-hours
jsonld:
- class_count: 8
  name: Columbia Context
  property_count: 3
  slug: columbia-context
layout: provider
modified: '2026-10-06'
name: Columbia University
nav: Providers
network: true
overview: 'Columbia University is listed with 9 APIs on the [APIs.io](https://apis.io/) network, including Locations API, and 8 more. Tagged areas include University, Higher Education, Education, Ivy League, and Private Research University.


  The Columbia University catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Columbia University''s developer surface includes engineering blog, authentication, code examples, and 35 more developer resources.'
plans:
- name: Columbia University Plans Pricing
  plan_count: 2
  slug: columbia-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 1
  name: Columbia University Rate Limits
  slug: columbia-rate-limits
rules:
- authorship: derived
  effective_rule_count: 0
  extends: []
  name: Columbia University API Rules
  rule_count: 0
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 0
  slug: columbia-rules
score:
  band: developing
  composite: 40.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.22
      facet: regulatory
      mean: 18.4
      score: 16.9
      weight: 0.15
    base: 40.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.99
  coverage:
    artifact_dirs: 30
    catalog_earned: 49.8
    catalog_earned_first_party: 0.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 5.7
  facets:
    access_clarity: 14.9
    contract_governance: 22.0
    contract_quality: 77.4
    developer_ergonomics: 32.6
    discoverability: 62.5
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 34.3
  provenance:
    agentic_access: first-party
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/columbia/columbia-2026-06-20T174808.png
security:
- kind: authentication
  name: Columbia University Authentication
  slug: columbia-authentication
  summary_line: 6 schemes
- kind: domain-security
  name: Columbia University Domain Security
  slug: columbia-domain-security
  summary_line: TLSv1.3 · DMARC
slug: columbia
tags:
- University
- Higher Education
- Education
- Ivy League
- Private Research University
- United States
- New York
- Identity Federation
- Library
- Open Data
- Research Repository
- Research Data
- Course Catalog
- Campus Life
website: https://www.columbia.edu/
---
