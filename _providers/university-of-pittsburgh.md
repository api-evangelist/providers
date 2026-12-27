---
access_model:
  confidence: high
  label: Free · Registration required for Project Tycho, none for the rest
  onboarding: unknown
  pricing: free
  public: true
  source:
  - authentication
  - openapi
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
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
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
  score: 22.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: WPRDC is a regional open data portal led by the University Center for Social and Urban Research (UCSUR) at the University of Pittsburgh, in partnership with Allegheny County and the City of Pittsburgh
  name: Western Pennsylvania Regional Data Center (WPRDC) CKAN API
  slug: wprdc-ckan
- description: The University Library System publishes dozens of open-access journals on PKP Open Journal Systems that ULS self-hosts, each with a conformant OAI-PMH 2.0 provider on a pitt.edu host. anthro-age.pitt.
  name: ULS E-Journal Publishing — OAI-PMH 2.0 providers
  slug: uls-ejournal-oai
- description: The University of Pittsburgh's campus-wide single sign-on identity provider. Its SAML 2.0 metadata is publicly readable at the canonical Shibboleth /idp/shibboleth location, declares the shibmd namesp
  name: Pitt Passport (Shibboleth SAML 2.0 Identity Provider)
  slug: pitt-passport-idp
- description: D-Scholarship@Pitt is the University Library System's institutional repository of research and scholarly output. The content, the collections and the DataCite DOIs are Pitt's; the platform and the OAI
  name: D-Scholarship@Pitt Institutional Repository (Hyku Commons) — tenant
  slug: d-scholarship-oai
- description: PittAPI is an unofficial, community-maintained Python library published by the Pitt Computer Science Club that scrapes University of Pittsburgh web sources for courses, dining, library, news, laundry,
  name: PittAPI (Pitt Computer Science Club) — student-built
  slug: pittapi
- baseURL: https://www.tycho.pitt.edu/api
  baseurl_source: declared
  description: Filtered retrieval of Project Tycho surveillance rows.
  name: University of Pittsburgh Data API
  slug: university-of-pittsburgh-data-api
- baseURL: https://www.tycho.pitt.edu/api
  baseurl_source: declared
  description: Listings of the controlled values available for each variable of the Project Tycho Pre-compiled Data Format version 1.0, except PeriodStartDate and PeriodEndDate.
  name: University of Pittsburgh Variables API
  slug: university-of-pittsburgh-variables-api
artifact_total: 18
common:
- group: commercial
  title: GPL-2.0
  type: License
  url: https://github.com/pittcsc/PittAPI/blob/dev/LICENSE
- group: company
  title: ''
  type: Website
  url: https://www.pitt.edu
- group: docs
  title: ''
  type: Documentation
  url: https://www.tycho.pitt.edu/dataset/api/
- group: docs
  title: ''
  type: APIReference
  url: https://www.tycho.pitt.edu/dataset/api/
- group: other
  title: ''
  type: OpenData
  url: https://data.wprdc.org
- group: other
  title: ''
  type: OpenData
  url: https://data.wprdc.org/data.json
- group: other
  title: ''
  type: OpenData
  url: https://www.ucsur.pitt.edu/western-pennsylvania-regional-data-center-wprdc
- group: other
  title: ''
  type: ResearchRepository
  url: https://www.library.pitt.edu/d-scholarship
- group: other
  title: ''
  type: ResearchRepository
  url: https://www.cadb.pitt.edu/
- group: other
  title: ''
  type: ResearchRepository
  url: https://www.library.pitt.edu/publishing-open-access
- group: build
  title: ''
  type: LibraryCatalog
  url: https://pittcat.pitt.edu
- group: build
  title: ''
  type: LibraryCatalog
  url: https://www.library.pitt.edu
- group: learn
  title: ''
  type: CourseCatalog
  url: https://catalog.upp.pitt.edu
- group: other
  title: ''
  type: IdentityFederation
  url: https://passport.pitt.edu/idp/shibboleth
- group: other
  title: ''
  type: IdentityFederation
  url: https://mdq.incommon.org/entities/https%3A%2F%2Fpassport.pitt.edu%2Fidp%2Fshibboleth
- group: other
  title: ''
  type: ResearchComputing
  url: https://crc.pitt.edu
- group: other
  title: ''
  type: AIPolicy
  url: https://www.technology.pitt.edu/ai
- group: build
  title: ''
  type: AITooling
  url: https://www.technology.pitt.edu/services/pitt-ai
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ulsdevteam
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/University-of-Pittsburgh
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/pittcsc/PittAPI
- group: operate
  title: ''
  type: Status
  url: https://status.pitt.edu
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pitt.edu/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.technology.pitt.edu/help
- group: company
  title: ''
  type: Blog
  url: https://www.pitt.edu/pittwire
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/university-of-pittsburgh/
- group: docs
  href: https://artifacts.apis.io/university-of-pittsburgh/openapi/_original/university-of-pittsburgh-project-tycho-api-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/university-of-pittsburgh-project-tycho-api-openapi.yml
- group: design
  href: https://artifacts.apis.io/university-of-pittsburgh/conformance/university-of-pittsburgh-education-standards-conformance.yml
  title: ''
  type: Conformance
  url: conformance/university-of-pittsburgh-education-standards-conformance.yml
- group: auth
  href: https://artifacts.apis.io/university-of-pittsburgh/authentication/university-of-pittsburgh-authentication.yml
  title: ''
  type: Authentication
  url: authentication/university-of-pittsburgh-authentication.yml
- group: auth
  href: https://artifacts.apis.io/university-of-pittsburgh/scopes/university-of-pittsburgh-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/university-of-pittsburgh-scopes.yml
- group: design
  href: https://artifacts.apis.io/university-of-pittsburgh/errors/university-of-pittsburgh-errors.yml
  title: ''
  type: ErrorCatalog
  url: errors/university-of-pittsburgh-errors.yml
- group: design
  href: https://artifacts.apis.io/university-of-pittsburgh/lifecycle/university-of-pittsburgh-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/university-of-pittsburgh-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/university-of-pittsburgh/vocabulary/university-of-pittsburgh-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/university-of-pittsburgh-vocabulary.yml
- group: docs
  href: https://artifacts.apis.io/university-of-pittsburgh/json-schema/university-of-pittsburgh-project-tycho-data-row.json
  title: ''
  type: JSONSchema
  url: json-schema/university-of-pittsburgh-project-tycho-data-row.json
- group: docs
  href: https://artifacts.apis.io/university-of-pittsburgh/json-schema/university-of-pittsburgh-wprdc-ckan-action-envelope.json
  title: ''
  type: JSONSchema
  url: json-schema/university-of-pittsburgh-wprdc-ckan-action-envelope.json
- group: build
  href: https://artifacts.apis.io/university-of-pittsburgh/examples/university-of-pittsburgh-examples-manifest.yml
  title: ''
  type: Examples
  url: examples/university-of-pittsburgh-examples-manifest.yml
- group: design
  href: https://artifacts.apis.io/university-of-pittsburgh/rules/university-of-pittsburgh-rules.yml
  title: ''
  type: Rules
  url: rules/university-of-pittsburgh-rules.yml
- group: design
  href: https://artifacts.apis.io/university-of-pittsburgh/json-ld/university-of-pittsburgh-context.jsonld
  title: ''
  type: DataModel
  url: json-ld/university-of-pittsburgh-context.jsonld
- group: auth
  href: https://artifacts.apis.io/university-of-pittsburgh/security/university-of-pittsburgh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/university-of-pittsburgh-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-pittsburgh/plans/university-of-pittsburgh-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/university-of-pittsburgh-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/university-of-pittsburgh/rate-limits/university-of-pittsburgh-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/university-of-pittsburgh-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-pittsburgh/finops/university-of-pittsburgh-finops.yml
  title: ''
  type: FinOps
  url: finops/university-of-pittsburgh-finops.yml
- group: other
  href: https://artifacts.apis.io/university-of-pittsburgh/review.yml
  title: ''
  type: Review
  url: review.yml
- group: other
  href: https://artifacts.apis.io/university-of-pittsburgh/privacy/university-of-pittsburgh-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/university-of-pittsburgh-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/university-of-pittsburgh/ai-preferences/university-of-pittsburgh-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/university-of-pittsburgh-ai-preferences.yml
created: '2026-06-03'
description: 'The University of Pittsburgh is a public research university in Pittsburgh, Pennsylvania, ranked #271 in the QS World University Rankings 2025. It operates no central developer portal, no API gateway and no institution-wide developer program — developer.pitt.edu and apis.pitt.edu do not resolve, and www.pitt.edu serves neither apis.json nor llms.txt. What it does operate is four unrelated machine-readable surfaces built by four different units that share no identifier, no envelope, no error model and no case convention: Project Tycho, a global epidemiological surveillance API at www.tycho.pitt.edu built in the Public Health Dynamics Laboratory; the Western Pennsylvania Regional Data Center, a CKAN 2.11.6 open data portal led by Pitt''s UCSUR in partnership with Allegheny County and the City of Pittsburgh; the University Library System''s E-Journal Publishing platform, a self-hosted PKP Open Journal Systems estate on ULS''s own machines serving conformant OAI-PMH 2.0 across
  dozens of journals and 14,470 Crossref-registered DOIs; and Pitt Passport, the campus Shibboleth SAML 2.0 identity provider registered in InCommon and eduGAIN. None of the four publishes an OpenAPI, a changelog, a deprecation policy or a status page, and Project Tycho serves a rejected credential with HTTP 200 and an HTML sentence. Two further surfaces carrying Pitt''s name are tenancies rather than Pitt''s engineering: D-Scholarship@Pitt is now a Hyku Commons tenant (d-scholarship.pitt.edu CNAMEs to pittir.hykucommons.org), and PittAPI is an unofficial library written by a student club. This profile was rebuilt on 2026-08-30 under the university pipeline, which settles who operates a surface before saving anything about it.'
examples:
- key_count: 11
  name: University of Pittsburgh Project Tycho Requests
  slug: university-of-pittsburgh-project-tycho-requests
- key_count: 3
  name: University of Pittsburgh Wprdc Ckan Status Show
  slug: university-of-pittsburgh-wprdc-ckan-status-show
finops:
- has_sources: true
  method: generated
  name: University of Pittsburgh Finops
  primary_unit: ''
  service_category: Education
  slug: university-of-pittsburgh-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/university-of-pittsburgh.png
json_schemas:
- name: Project Tycho Pre-compiled Data Format v1.0 — surveillance row
  property_count: 19
  slug: university-of-pittsburgh-project-tycho-data-row
- name: WPRDC CKAN Action API response envelope
  property_count: 4
  slug: university-of-pittsburgh-wprdc-ckan-action-envelope
jsonld:
- class_count: 13
  name: University Of Pittsburgh Context
  property_count: 9
  slug: university-of-pittsburgh-context
layout: provider
modified: '2026-09-16'
name: University of Pittsburgh
nav: Providers
network: true
overview: 'University of Pittsburgh publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Data API, Variables API, and 5 more. Tagged areas include University, Higher Education, Education, United States, and Public Research University.


  The University of Pittsburgh catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  University of Pittsburgh''s developer surface includes documentation, API reference, status page, support, engineering blog, authentication, code examples, and 38 more developer resources.'
plans:
- name: University of Pittsburgh Plans Pricing
  plan_count: 2
  slug: university-of-pittsburgh-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 1
  name: University of Pittsburgh Rate Limits
  slug: university-of-pittsburgh-rate-limits
rules:
- authorship: derived
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: University of Pittsburgh API Rules
  rule_count: 10
  severity_counts:
    error: 5
    hint: 0
    info: 0
    warn: 5
  slug: university-of-pittsburgh-rules
score:
  band: thin
  composite: 30.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 18.4
      score: 27.6
      weight: 0.15
    base: 28.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.99
  coverage:
    artifact_dirs: 23
    catalog_earned: 50.5
    catalog_earned_first_party: 0.0
    catalog_gap: 64.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 15.2
    contract_quality: 27.6
    developer_ergonomics: 34.9
    discoverability: 57.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 30.0
  provenance:
    conformance: derived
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
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/university-of-pittsburgh/university-of-pittsburgh-2026-06-20T200224.png
security:
- kind: authentication
  name: University of Pittsburgh Authentication
  slug: university-of-pittsburgh-authentication
  summary_line: api_key/none/saml · 6 schemes
- kind: domain-security
  name: University of Pittsburgh Domain Security
  slug: university-of-pittsburgh-domain-security
  summary_line: TLSv1.2 · HSTS · DNSSEC · DMARC
slug: university-of-pittsburgh
tags:
- University
- Higher Education
- Education
- United States
- Public Research University
- Research Data
- Open Data
- Epidemiology
- Public Health
- Civic Data
- Scholarly Publishing
- Institutional Repository
- Library
- Identity Federation
- OAI-PMH
- Open Access
website: https://www.pitt.edu
---
