---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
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
    auth_clarity: false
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
  score: 24.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Yale University Agentic Access
  operation_count: 13
  slug: yale-agentic-access
  summary_line: 13 operations
api_count: 4
apis:
- baseURL: https://dataverse.yale.edu
  baseurl_source: contract
  description: 'Search and discovery across LUX scopes, returning Linked Art OrderedCollectionPage documents in JSON-LD. LUX is Yale''s own platform: the frontend, middle tier, Varnish cache, MarkLogic backend and dat'
  name: LUX Collections Discovery — Search API
  slug: yale-search-api
- baseURL: https://lux.collections.yale.edu
  baseurl_source: declared
  description: Retrieves a single entity from LUX as a Linked Art JSON-LD document by type and identifier. Institution-operated on lux.collections.yale.edu.
  name: LUX Collections Discovery — Documents API
  slug: yale-documents-api
- baseURL: https://lux.collections.yale.edu
  baseurl_source: declared
  description: Faceted aggregation over LUX search results, returning an OrderedCollectionPage of facet values and occurrence counts. Institution-operated on lux.collections.yale.edu.
  name: LUX Collections Discovery — Facets API
  slug: yale-facets-api
- baseURL: https://lux.collections.yale.edu
  baseurl_source: declared
  description: Related-entity discovery across LUX, returning an OrderedCollectionPage of documents connected to a given URI. Institution-operated on lux.collections.yale.edu.
  name: LUX Collections Discovery — Related API
  slug: yale-related-api
- baseURL: https://lux.collections.yale.edu
  baseurl_source: declared
  conformant_ops: 1
  description: Advanced-search configuration metadata for LUX, describing searchable terms by scope, search options and stop words. Verified 200 returning 43,502 bytes of JSON on 2026-08-19.
  name: LUX Collections Discovery — Configuration API
  slug: yale-configuration-api
- description: Yale's institution-operated developer portal documents four Portal APIs — Buildings (name and location of Yale campus buildings), Courses, Course Subjects and GatewayServiceMetrics. Yale's own page ca
  name: Yale API Portal — Portal APIs
  slug: portal
- description: Returns course-offering information for a given termCode and subjectCode — titles, descriptions, instructors, meeting times, prerequisites and distributional designations — in JSON or XML. Live and ga
  name: Yale Courses Web Service v3
  slug: courses
- description: Eleven services delivered by Yale's Integration Competency Center covering Yale identities (People Hub — PeopleService, GetPeopleService, LimitedPeopleService, SearchByIndividual, GetAppointmentServic
  name: Yale Enterprise (SOA) Services
  slug: enterprise-soa
- description: EliScholar is Yale's digital platform for scholarly publishing, and its OAI-PMH endpoint is live — Identify returned protocol version 2.0 with repositoryName "EliScholar – A Digital Platform for Schol
  name: EliScholar OAI-PMH (bepress Digital Commons tenancy)
  slug: elischolar
- description: Yale Course Search (courses.yale.edu) and the Yale University Publications bulletin (catalog.yale.edu) are the institution's public course-catalog surfaces. Both are Leepfrog CourseLeaf tenancies — co
  name: Yale Course Search and University Publications (CourseLeaf tenancy)
  slug: course-catalog
- baseURL: https://auth.yale.edu
  baseurl_source: contract
  description: SAML 2.0 entity metadata
  name: Yale University Federation API
  slug: yale-federation-api
- baseURL: https://collections.library.yale.edu
  baseurl_source: contract
  description: IIIF Presentation 3.0 manifests for digitized objects
  name: Yale University IIIF API
  slug: yale-iiif-api
- baseURL: https://dataverse.yale.edu
  baseurl_source: contract
  conformant_ops: 3
  description: Deployment identity, version and metrics
  name: Yale University Info API
  slug: yale-info-api
artifact_total: 40
collections:
- collection_type: open
  name: LUX Yale Collections Discovery Configuration API
  slug: open-yale-configuration-api
- collection_type: open
  name: LUX Yale Collections Discovery Configuration Documents API
  slug: open-yale-documents-api
- collection_type: open
  name: LUX Yale Collections Discovery Configuration Facets API
  slug: open-yale-facets-api
- collection_type: open
  name: LUX Yale Collections Discovery Configuration Related API
  slug: open-yale-related-api
- collection_type: open
  name: LUX Yale Collections Discovery Configuration Search API
  slug: open-yale-search-api
common:
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/project-lux/lux-middletier/blob/main/LICENSE
- group: other
  href: https://artifacts.apis.io/yale/capabilities/yale-capability-edges.yml
  title: Yale University Business Capability Map
  type: CapabilityMap
  url: capabilities/yale-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.yale.edu/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.yale.edu/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.yale.edu/api-documentation
- group: docs
  title: ''
  type: APIReference
  url: https://developers.yale.edu/api-documentation/portal-apis
- group: operate
  title: ''
  type: Support
  url: https://developers.yale.edu/frequently-asked-questions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.yale.edu/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://your.yale.edu/policies-procedures
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/yalelibrary
- group: build
  title: ''
  type: GitHub
  url: https://github.com/yalelibrary
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/project-lux
- group: other
  title: ''
  type: ResearchRepository
  url: https://dataverse.yale.edu/
- group: build
  title: ''
  type: LibraryCatalog
  url: https://collections.library.yale.edu/
- group: learn
  title: ''
  type: CourseCatalog
  url: https://courses.yale.edu/
- group: other
  title: ''
  type: IdentityFederation
  url: https://auth.yale.edu/idp/shibboleth
- group: other
  title: ''
  type: ResearchComputing
  url: https://research.computing.yale.edu/
- group: other
  title: ''
  type: AIPolicy
  url: https://ai.yale.edu/
- group: build
  title: ''
  type: AITooling
  url: https://poorvucenter.yale.edu/AIguidance
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/yale-university/
- group: company
  title: ''
  type: Blog
  url: https://news.yale.edu/news-rss
- group: agent
  href: https://artifacts.apis.io/yale/agentic-access/yale-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/yale-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/yale/security/yale-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yale-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/yale/plans/yale-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/yale-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/yale/rate-limits/yale-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/yale-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/yale/finops/yale-finops.yml
  title: ''
  type: FinOps
  url: finops/yale-finops.yml
- group: other
  href: https://artifacts.apis.io/yale/review.yml
  title: ''
  type: Review
  url: review.yml
- group: auth
  href: https://artifacts.apis.io/yale/authentication/yale-authentication.yml
  title: ''
  type: x-authentication
  url: authentication/yale-authentication.yml
- group: auth
  href: https://artifacts.apis.io/yale/scopes/yale-scopes.yml
  title: ''
  type: x-scopes
  url: scopes/yale-scopes.yml
- group: design
  href: https://artifacts.apis.io/yale/errors/yale-errors.yml
  title: ''
  type: x-errors
  url: errors/yale-errors.yml
- group: design
  href: https://artifacts.apis.io/yale/lifecycle/yale-lifecycle.yml
  title: ''
  type: x-lifecycle
  url: lifecycle/yale-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/yale/conformance/yale-domain-standards.yml
  title: ''
  type: x-conformance
  url: conformance/yale-domain-standards.yml
- group: other
  href: https://artifacts.apis.io/yale/privacy/yale-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/yale-privacy-policy.yml
created: '2026-06-03'
description: 'Yale University is a private Ivy League research university in New Haven, Connecticut, United States, ranked #16 in the QS World University Rankings. Its programmable footprint is real but sharply bifurcated, and it is one of the few institutions in this cohort that operates its own contracts rather than only buying them. On the open side Yale runs LUX (lux.collections.yale.edu), a cross-collection discovery platform serving Linked Art JSON-LD over more than 41 million cultural-heritage records, built and published openly by Yale''s own project-lux engineering organization; Yale Dataverse (dataverse.yale.edu), a self-hosted research-data repository on Yale''s own AWS infrastructure minting DOIs under Yale''s own DataCite prefix 10.60600; IIIF Presentation 3.0 manifests from Yale University Library Digital Collections; and a signed SAML 2.0 Shibboleth identity-provider metadata document registered in InCommon. All four were probed live and answer anonymously. On the closed side,
  developers.yale.edu is a genuine institution-operated developer portal documenting eleven Enterprise (SOA) services and four Portal APIs — Buildings, Courses, Course Subjects, GatewayServiceMetrics — but Yale''s own pages describe these as internal and private: the SOA tier uses basic authentication via a provisioned service account, and a Portal API key can only be requested by someone holding a valid Yale NetID. The gateway at gw.its.yale.edu is live and answers an anonymous call with "Invalid API Key", so the surface exists and is simply not open. An earlier profile of this repository described the Courses Web Service as returning "public information"; that is corrected here. Two further surfaces carry Yale''s name but not Yale''s engineering and are recorded as tenant relationships rather than as Yale contracts: EliScholar (elischolar.library.yale.edu), whose OAI-PMH endpoint is live but whose Identify response gives an Elsevier bepress Digital Commons admin contact, and the course
  catalog at courses.yale.edu / catalog.yale.edu, which is a Leepfrog CourseLeaf tenancy. Yale publishes no open-data portal, no llms.txt and no security.txt.'
examples:
- key_count: 2
  name: Yale University Dataverse Info Version Example
  slug: yale-dataverse-info-version-example
- key_count: 2
  name: Yale University Dataverse Metrics Datasets Example
  slug: yale-dataverse-metrics-datasets-example
- key_count: 2
  name: Yale University Dataverse Search Example
  slug: yale-dataverse-search-example
- key_count: 2
  name: Yale University Getdocument Example
  slug: yale-getDocument-example
- key_count: 15
  name: Yale University Iiif Manifest Example
  slug: yale-iiif-manifest-example
- key_count: 2
  name: Yale University Search Example
  slug: yale-search-example
- key_count: 2
  name: Yale University Searchestimate Example
  slug: yale-searchEstimate-example
finops:
- has_sources: true
  method: generated
  name: Yale University Finops
  primary_unit: ''
  service_category: Education
  slug: yale-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/yale.png
json_schemas:
- name: LUX Linked Art Entity
  property_count: 14
  slug: yale-linkedartentity
- name: LUX OrderedCollection
  property_count: 8
  slug: yale-orderedcollection
- name: LUX OrderedCollectionPage
  property_count: 7
  slug: yale-orderedcollectionpage
json_structures:
- name: Yale University Linkedartentity Structure
  property_count: 13
  slug: yale-linkedartentity-structure
- name: Yale University Orderedcollectionpage Structure
  property_count: 7
  slug: yale-orderedcollectionpage-structure
jsonld:
- class_count: 10
  name: Yale Context
  property_count: 17
  slug: yale-context
layout: provider
modified: '2026-08-19'
name: Yale University
nav: Providers
network: true
overview: 'Yale University publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including LUX Collections Discovery — Search API, LUX Collections Discovery — Documents API, LUX Collections Discovery — Facets API, and 10 more. Tagged areas include University, Higher Education, Education, United States, and Ivy League.


  The Yale University catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Yale University''s developer surface includes documentation, API reference, support, GitHub presence, engineering blog, and 28 more developer resources.'
plans:
- name: Yale University Plans Pricing
  plan_count: 2
  slug: yale-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 1
  name: Yale University Rate Limits
  slug: yale-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Yale University — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: yale-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Yale University API Rules
  rule_count: 6
  severity_counts:
    error: 2
    hint: 0
    info: 1
    warn: 3
  slug: yale-rules
scopes:
- name: Yale University Scopes
  scope_count: 4
  slug: yale-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 37.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.77
      facet: regulatory
      mean: 18.4
      score: 23.5
      weight: 0.15
    base: 37.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.91
  coverage:
    artifact_dirs: 26
    catalog_earned: 53.3
    catalog_earned_first_party: 0.0
    catalog_gap: 61.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 9.8
    contract_quality: 58.9
    developer_ergonomics: 32.6
    discoverability: 62.5
    operational_transparency: 9.5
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
  previous_composite: 37.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/yale/yale-2026-06-20T201720.png
security:
- kind: authentication
  name: Yale University Authentication
  slug: yale-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Yale University Domain Security
  slug: yale-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: yale
tags:
- University
- Higher Education
- Education
- United States
- Ivy League
- Research
- Research Data
- Research Repository
- Identity Federation
- Library
- Cultural Heritage
- Linked Data
- IIIF
- Course Catalog
website: https://www.yale.edu/
---
