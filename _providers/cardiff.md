---
access_model:
  confidence: high
  label: Free · Access granted on request (email integration@cardiff.ac.uk)
  onboarding: unknown
  pricing: free
  public: false
  source:
  - authentication
  - documentation
  trial: false
  try_now: false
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
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
  score: 19.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Cardiff University Agentic Access
  operation_count: 26
  slug: cardiff-agentic-access
  summary_line: 26 operations
api_count: 5
apis:
- baseURL: https://api.data.cardiff.ac.uk/courses/v1
  baseurl_source: declared
  description: Course records, descriptions and structure for taught programmes. 4 operation(s), from Cardiff's own CoursesApi contract on the api.data.cardiff.ac.uk gateway (base path /courses/v1).
  name: Cardiff University Courses API
  slug: cardiff-courses-api
- baseURL: https://api.data.cardiff.ac.uk/courses/v1
  baseurl_source: declared
  description: Clearing and adjustment availability against the course catalogue. 1 operation(s), from Cardiff's own CoursesApi contract on the api.data.cardiff.ac.uk gateway (base path /courses/v1).
  name: Cardiff University Clearing Adjustments API
  slug: cardiff-clearing-adjustments-api
- baseURL: https://api.data.cardiff.ac.uk/courses/v1
  baseurl_source: declared
  description: Course grouping records exposed by the Courses contract. 1 operation(s), from Cardiff's own CoursesApi contract on the api.data.cardiff.ac.uk gateway (base path /courses/v1).
  name: Cardiff University Groups API
  slug: cardiff-groups-api
- baseURL: https://api.data.cardiff.ac.uk/modules/v1
  baseurl_source: declared
  description: Module records and module catalogues for taught modules. 5 operation(s), from Cardiff's own ModulesApi contract on the api.data.cardiff.ac.uk gateway (base path /modules/v1).
  name: Cardiff University Modules API
  slug: cardiff-modules-api
- baseURL: https://api.data.cardiff.ac.uk/modules/v1
  baseurl_source: declared
  description: Assessments attached to a module, filterable by academic year. 1 operation(s), from Cardiff's own ModulesApi contract on the api.data.cardiff.ac.uk gateway (base path /modules/v1).
  name: Cardiff University Assessments API
  slug: cardiff-assessments-api
- baseURL: https://api.data.cardiff.ac.uk/modules/v1
  baseurl_source: declared
  description: Module occurrences, including the VLE (learn) occurrence records. 4 operation(s), from Cardiff's own ModulesApi contract on the api.data.cardiff.ac.uk gateway (base path /modules/v1).
  name: Cardiff University Occurrences API
  slug: cardiff-occurrences-api
- baseURL: https://api.data.cardiff.ac.uk/modules/v1
  baseurl_source: declared
  description: Year-on-year module rollover mapping. 2 operation(s), from Cardiff's own ModulesApi contract on the api.data.cardiff.ac.uk gateway (base path /modules/v1).
  name: Cardiff University Rollover API
  slug: cardiff-rollover-api
- baseURL: https://api.data.cardiff.ac.uk/lookups/v1
  baseurl_source: declared
  description: Reference list of academic schools used across the University. 1 operation(s), from Cardiff's own LookupsApi contract on the api.data.cardiff.ac.uk gateway (base path /lookups/v1).
  name: Cardiff University Schools API
  slug: cardiff-schools-api
- baseURL: https://api.data.cardiff.ac.uk/lookups/v1
  baseurl_source: declared
  description: Reference list of subject codes. 1 operation(s), from Cardiff's own LookupsApi contract on the api.data.cardiff.ac.uk gateway (base path /lookups/v1).
  name: Cardiff University Subjects API
  slug: cardiff-subjects-api
- baseURL: https://api.data.cardiff.ac.uk/lookups/v1
  baseurl_source: declared
  description: Reference list of study levels. 1 operation(s), from Cardiff's own LookupsApi contract on the api.data.cardiff.ac.uk gateway (base path /lookups/v1).
  name: Cardiff University Levels API
  slug: cardiff-levels-api
- baseURL: https://api.data.cardiff.ac.uk/lookups/v1
  baseurl_source: declared
  description: Reference list of semester codes. 1 operation(s), from Cardiff's own LookupsApi contract on the api.data.cardiff.ac.uk gateway (base path /lookups/v1).
  name: Cardiff University Semesters API
  slug: cardiff-semesters-api
- baseURL: https://api.data.cardiff.ac.uk/lookups/v1
  baseurl_source: declared
  description: Reference list of qualification codes. 1 operation(s), from Cardiff's own LookupsApi contract on the api.data.cardiff.ac.uk gateway (base path /lookups/v1).
  name: Cardiff University Qualifications API
  slug: cardiff-qualifications-api
- baseURL: https://api.data.cardiff.ac.uk/lookups/v1
  baseurl_source: declared
  description: Reference list of academic years. 1 operation(s), from Cardiff's own LookupsApi contract on the api.data.cardiff.ac.uk gateway (base path /lookups/v1).
  name: Cardiff University Years API
  slug: cardiff-years-api
- baseURL: https://api.data.cardiff.ac.uk/publications/v1
  baseurl_source: declared
  description: Research publication records, keyed on the ORCA EPrints identifier. 2 operation(s), from Cardiff's own PublicationsApi contract on the api.data.cardiff.ac.uk gateway (base path /publications/v1).
  name: Cardiff University Publications API
  slug: cardiff-publications-api
- baseURL: https://api.data.cardiff.ac.uk/echo/v1
  baseurl_source: declared
  description: Gateway connectivity-test catch-all path. 1 operation(s), from Cardiff's own EchoTest contract on the api.data.cardiff.ac.uk gateway (base path /echo/v1).
  name: Cardiff University Echo Default API
  slug: cardiff-default-api
- baseURL: https://api.data.cardiff.ac.uk/echo/v1
  baseurl_source: declared
  description: Gateway connectivity-test endpoint. 1 operation(s), from Cardiff's own EchoTest contract on the api.data.cardiff.ac.uk gateway (base path /echo/v1).
  name: Cardiff University Echo Test API
  slug: cardiff-test-api
- description: Online Research @ Cardiff (ORCA) is Cardiff University's own EPrints institutional repository, listed as an IT service the University runs. Its OAI-PMH interface has been registered under Cardiff Univ
  name: ORCA OAI-PMH Interface
  slug: cardiff-orca-oai-pmh
- description: 'Cardiff University publishes IT service status on an Atlassian Statuspage at status.cardiff.ac.uk, which carries the standard Statuspage v2 JSON API. Verified live: summary.json returned 200 with 40 n'
  name: Cardiff University IT Status API
  slug: cardiff-status-api
- description: Cardiff's research data repository at research-data.cardiff.ac.uk is a Figshare for Institutions instance - the host CNAMEs to proxy-eu-01.figshare.com, and Cardiff's own DataCite repository client bl
  name: Cardiff University Research Data Repository (Figshare tenancy)
  slug: cardiff-research-data-repository
- description: research.cardiff.ac.uk is Cardiff's research information system, running on Clarivate Converis - the host CNAMEs to cu.converis.clarivate.com and the University's IT status page lists "Research Portal
  name: Cardiff University Research Portal (Converis tenancy)
  slug: cardiff-research-portal
- description: librarysearch.cardiff.ac.uk is Cardiff's discovery layer, an Ex Libris Primo view (vid=44WHELF_CAR:CAR) sitting on the WHELF shared Alma library management system; the IT status page lists ALMA, Primo
  name: Cardiff LibrarySearch (Ex Libris Primo tenancy)
  slug: cardiff-librarysearch
artifact_total: 59
collections:
- collection_type: open
  name: CoursesApi Assessments API
  slug: open-cardiff-assessments-api
- collection_type: open
  name: CoursesApi Assessments Clearing Adjustments API
  slug: open-cardiff-clearing-adjustments-api
- collection_type: open
  name: CoursesApi Assessments Courses API
  slug: open-cardiff-courses-api
- collection_type: open
  name: CoursesApi Assessments * API
  slug: open-cardiff-default-api
- collection_type: open
  name: CoursesApi Assessments Groups API
  slug: open-cardiff-groups-api
- collection_type: open
  name: CoursesApi Assessments Levels API
  slug: open-cardiff-levels-api
- collection_type: open
  name: CoursesApi Assessments Modules API
  slug: open-cardiff-modules-api
- collection_type: open
  name: CoursesApi Assessments Occurrences API
  slug: open-cardiff-occurrences-api
- collection_type: open
  name: CoursesApi Assessments Publications API
  slug: open-cardiff-publications-api
- collection_type: open
  name: CoursesApi Assessments Qualifications API
  slug: open-cardiff-qualifications-api
- collection_type: open
  name: CoursesApi Assessments Rollover API
  slug: open-cardiff-rollover-api
- collection_type: open
  name: CoursesApi Assessments Schools API
  slug: open-cardiff-schools-api
- collection_type: open
  name: CoursesApi Assessments Semesters API
  slug: open-cardiff-semesters-api
- collection_type: open
  name: CoursesApi Assessments Subjects API
  slug: open-cardiff-subjects-api
- collection_type: open
  name: CoursesApi Assessments Test API
  slug: open-cardiff-test-api
- collection_type: open
  name: CoursesApi Assessments Years API
  slug: open-cardiff-years-api
common:
- group: design
  href: https://artifacts.apis.io/cardiff/rules/cardiff-rules.yml
  title: ''
  type: Spectral
  url: rules/cardiff-rules.yml
- group: design
  href: https://artifacts.apis.io/cardiff/rules/cardiff-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/cardiff-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/cardiff/json-ld/cardiff-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cardiff-context.jsonld
- group: design
  href: https://artifacts.apis.io/cardiff/vocabulary/cardiff-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cardiff-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/cardiff/data-model/cardiff-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cardiff-data-model.yml
- group: design
  href: https://artifacts.apis.io/cardiff/conformance/cardiff-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cardiff-conformance.yml
- group: auth
  href: https://artifacts.apis.io/cardiff/well-known/cardiff-orca-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cardiff-orca-security.txt
- group: agent
  href: https://artifacts.apis.io/cardiff/well-known/cardiff-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cardiff-well-known.yml
- group: other
  href: https://artifacts.apis.io/cardiff/hosts/cardiff-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/cardiff-hosts.yml
- group: build
  href: https://artifacts.apis.io/cardiff/integrations/cardiff-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/cardiff-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cardiff/vendors/cardiff-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/cardiff-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://www.cardiff.ac.uk/news/
- group: company
  title: ''
  type: Website
  url: https://www.cardiff.ac.uk/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://data.cardiff.ac.uk/devportal/
- group: other
  title: ''
  type: OpenData
  url: https://data.cardiff.ac.uk/
- group: other
  title: Cardiff University Shibboleth IdP (UK Access Management Federation)
  type: IdentityFederation
  url: https://idp.cardiff.ac.uk/idp/shibboleth
- group: other
  title: UK Access Management Federation metadata aggregate (carries Cardiff's curated entity)
  type: IdentityFederation
  url: http://metadata.ukfederation.org.uk/ukfederation-metadata.xml
- group: other
  title: ORCA - Online Research @ Cardiff (EPrints)
  type: ResearchRepository
  url: https://orca.cardiff.ac.uk/
- group: other
  title: Cardiff University Research Data Repository
  type: ResearchRepository
  url: https://research-data.cardiff.ac.uk/
- group: build
  title: ''
  type: LibraryCatalog
  url: https://librarysearch.cardiff.ac.uk/
- group: learn
  title: Courses, Modules and Lookups APIs on the Cardiff gateway
  type: CourseCatalog
  url: https://data.cardiff.ac.uk/devportal/
- group: other
  title: Advanced Research Computing @ Cardiff (ARCCA)
  type: ResearchComputing
  url: https://arcca.github.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ARCCA
- group: build
  title: Cardiff NLP research group
  type: GitHubOrganization
  url: https://github.com/cardiffnlp
- group: operate
  title: ''
  type: Status
  url: https://status.cardiff.ac.uk/
- group: other
  title: Cardiff Information Literacy Resource Bank - generative AI guidance
  type: AIPolicy
  url: https://sites.cardiff.ac.uk/ilrb/using-gen-ai-to-support-your-literature-searching/
- group: commercial
  title: ''
  type: TermsOfService
  url: http://www.cardiff.ac.uk/terms/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/cardiff-university/
- group: design
  href: https://artifacts.apis.io/cardiff/conformance/cardiff-education-standards.yml
  title: Education-regime domain standard conformance
  type: Conformance
  url: conformance/cardiff-education-standards.yml
- group: other
  href: https://artifacts.apis.io/cardiff/capabilities/cardiff-capability-edges.yml
  title: Cardiff University Business Capability Map
  type: X-CapabilityMap
  url: capabilities/cardiff-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cardiff/agentic-access/cardiff-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cardiff-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cardiff/security/cardiff-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cardiff-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cardiff/authentication/cardiff-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cardiff-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cardiff/scopes/cardiff-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cardiff-scopes.yml
- group: commercial
  href: https://artifacts.apis.io/cardiff/plans/cardiff-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cardiff-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cardiff/rate-limits/cardiff-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cardiff-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cardiff/finops/cardiff-finops.yml
  title: ''
  type: FinOps
  url: finops/cardiff-finops.yml
- group: other
  href: https://artifacts.apis.io/cardiff/review.yml
  title: ''
  type: Review
  url: review.yml
created: '2026-06-03'
description: 'Cardiff University is a public research university in Cardiff, Wales, and a member of the Russell Group. Unusually for a UK institution it operates its own API gateway rather than only buying one: api.data.cardiff.ac.uk runs WSO2 API Manager under the University''s own registrable domain and serves five institution-authored REST contracts - Courses, Modules, Lookups, Publications and an Echo connectivity test - published through a developer portal at data.cardiff.ac.uk/devportal. Access is OAuth2 client-credentials and is not open self-serve: external developers must email integration@cardiff.ac.uk with a use case before an application can be created. As of a probe on 2026-08-30 both data.cardiff.ac.uk and api.data.cardiff.ac.uk 302-redirect every path to the University''s service-unavailable page at outage.cf.ac.uk, so nothing on the gateway is callable from outside at this moment; the contracts in this repository were harvested while it was up. Beyond the gateway, Cardiff''s
  genuinely institution-operated machine-readable surfaces are its Shibboleth identity federation membership (a registered UK Access Management Federation IdP), the OAI-PMH interface of its own EPrints repository ORCA, its DataCite repository client and DOI prefix 10.17035, and the ARCCA research-computing GitHub organisation. Its research data repository, research portal and library discovery layer are vendor platforms running under Cardiff subdomains - Figshare, Clarivate Converis and Ex Libris respectively - and are recorded here as tenant relationships, not as Cardiff''s engineering.'
examples:
- key_count: 2
  name: Cardiff University Courses List Example
  slug: cardiff-courses-list-example
- key_count: 2
  name: Cardiff University Lookups Schools Example
  slug: cardiff-lookups-schools-example
- key_count: 2
  name: Cardiff University Modules List Example
  slug: cardiff-modules-list-example
- key_count: 2
  name: Cardiff University Publications List Example
  slug: cardiff-publications-list-example
finops:
- has_sources: true
  method: generated
  name: Cardiff University Finops
  primary_unit: ''
  service_category: Education
  slug: cardiff-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cardiff.png
json_schemas:
- name: assessment
  property_count: 11
  slug: cardiff-assessment
- name: Course
  property_count: 19
  slug: cardiff-course
- name: Meta
  property_count: 5
  slug: cardiff-meta
- name: Module
  property_count: 10
  slug: cardiff-module
- name: Publication
  property_count: 31
  slug: cardiff-publication
json_structures:
- name: Cardiff University Course Structure
  property_count: 13
  slug: cardiff-course-structure
- name: Cardiff University Module Structure
  property_count: 10
  slug: cardiff-module-structure
- name: Cardiff University Publication Structure
  property_count: 16
  slug: cardiff-publication-structure
jsonld:
- class_count: 5
  name: Cardiff Context
  property_count: 4
  slug: cardiff-context
layout: provider
modified: '2026-10-06'
name: Cardiff University
nav: Providers
network: true
overview: 'Cardiff University publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Courses API, Clearing Adjustments API, Groups API, and 18 more. Tagged areas include Education, Higher Education, University, Public Research University, and United Kingdom.


  The Cardiff University catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Cardiff University''s developer surface includes engineering blog, status page, authentication, and 35 more developer resources.'
plans:
- name: Cardiff University Plans Pricing
  plan_count: 2
  slug: cardiff-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 1
  name: Cardiff University Rate Limits
  slug: cardiff-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Cardiff University — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: cardiff-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 5
  extends: []
  name: Cardiff University API Rules
  rule_count: 5
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 4
  slug: cardiff-rules
scopes:
- name: Cardiff University Scopes
  scope_count: 2
  slug: cardiff-scopes
  summary_line: 2 scopes · implicit
score:
  band: thin
  composite: 38.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 18.4
      score: 29.8
      weight: 0.15
    base: 37.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.75
  coverage:
    artifact_dirs: 30
    catalog_earned: 63.8
    catalog_earned_first_party: 0.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 7.0
  facets:
    access_clarity: 23.4
    contract_governance: 28.0
    contract_quality: 58.2
    developer_ergonomics: 23.3
    discoverability: 73.2
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 31.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/cardiff/cardiff-2026-06-20T173956.png
security:
- kind: authentication
  name: Cardiff University Authentication
  slug: cardiff-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Cardiff University Domain Security
  slug: cardiff-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cardiff
tags:
- Education
- Higher Education
- University
- Public Research University
- United Kingdom
- Wales
- Russell Group
- Open Data
- Course Catalog
- Research Repository
- Identity Federation
- Research Computing
- Publications
website: https://www.cardiff.ac.uk/
---
