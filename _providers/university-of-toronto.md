---
access_model:
  confidence: high
  label: Free
  onboarding: unknown
  pricing: free
  public: true
  source:
  - probed
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: University of Toronto Agentic Access
  operation_count: 6
  slug: university-of-toronto-agentic-access
  summary_line: 6 operations
api_count: 6
apis:
- description: The University of Toronto's Shibboleth identity provider, entityID https://idpz.utorauth.utoronto.ca/shibboleth, serving signed SAML 2.0 metadata from the University's own utorauth.utoronto.ca host. R
  name: UTORauth Shibboleth Identity Provider (SAML 2.0 metadata)
  slug: utorauth-shibboleth-idp
- description: OAI-PMH 2.0 harvesting endpoint for TSpace, the University of Toronto Libraries institutional research repository. The repository is the University's — Identify returns repositoryName "TSpace" with ad
  name: TSpace Institutional Repository (OAI-PMH) — tenant on Scholaris
  slug: tspace-oai-pmh
- description: 'The DSpace 8.4 HAL REST API serving TSpace. Verified live on 2026-08-19: the root document returns dspaceName "TSpace", dspaceVersion "DSpace 8.4" and a link index covering communities, collections, i'
  name: TSpace DSpace REST API — tenant on Scholaris
  slug: tspace-dspace-rest
- description: The University of Toronto's research data repository collection inside Borealis, the Canadian Dataverse Repository operated by Scholars Portal for the Ontario Council of University Libraries. Verified
  name: U of T Dataverse (Borealis) — tenant
  slug: uoft-dataverse-borealis
- baseURL: https://api.easi.utoronto.ca/ttb
  baseurl_source: declared
  description: Course, section and meeting-time retrieval.
  name: University of Toronto Courses API
  slug: university-of-toronto-courses-api
- baseURL: https://api.easi.utoronto.ca/ttb
  baseurl_source: declared
  conformant_ops: 3
  description: Sessions, divisions, campuses and other search facets.
  name: University of Toronto Reference Data API
  slug: university-of-toronto-reference-data-api
artifact_total: 33
common:
- group: agent
  href: https://artifacts.apis.io/university-of-toronto/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/university-of-toronto/lifecycle/university-of-toronto-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/university-of-toronto-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/university-of-toronto/agentic-access/university-of-toronto-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/university-of-toronto-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/university-of-toronto/rules/university-of-toronto-rules.yml
  title: ''
  type: Spectral
  url: rules/university-of-toronto-rules.yml
- group: design
  href: https://artifacts.apis.io/university-of-toronto/json-ld/university-of-toronto-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/university-of-toronto-context.jsonld
- group: design
  href: https://artifacts.apis.io/university-of-toronto/data-model/university-of-toronto-data-model.yml
  title: ''
  type: DataModel
  url: data-model/university-of-toronto-data-model.yml
- group: design
  href: https://artifacts.apis.io/university-of-toronto/errors/university-of-toronto-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/university-of-toronto-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/university-of-toronto/llms/university-of-toronto-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/university-of-toronto-llms.txt
- group: agent
  href: https://artifacts.apis.io/university-of-toronto/well-known/university-of-toronto-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/university-of-toronto-well-known.yml
- group: other
  href: https://artifacts.apis.io/university-of-toronto/hosts/university-of-toronto-hosts.yml
  title: ''
  type: Hosts
  url: hosts/university-of-toronto-hosts.yml
- group: build
  href: https://artifacts.apis.io/university-of-toronto/integrations/university-of-toronto-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/university-of-toronto-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/university-of-toronto/vendors/university-of-toronto-vendors.yml
  title: ''
  type: Vendors
  url: vendors/university-of-toronto-vendors.yml
- group: build
  title: ''
  type: SDKs
  url: https://www.utoronto.ca/libraries
- group: company
  title: ''
  type: BlogRSS
  url: https://www.utoronto.ca/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.utoronto.ca/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://www.utoronto.ca/llms.txt
- group: learn
  title: ''
  type: CourseCatalog
  url: https://ttb.utoronto.ca/
- group: other
  title: ''
  type: IdentityFederation
  url: https://idpz.utorauth.utoronto.ca/idp/shibboleth
- group: other
  title: ''
  type: ResearchRepository
  url: https://utoronto.scholaris.ca/
- group: build
  title: ''
  type: LibraryCatalog
  url: https://onesearch.library.utoronto.ca/
- group: other
  title: ''
  type: ResearchComputing
  url: https://docs.scinet.utoronto.ca/
- group: other
  title: ''
  type: AIPolicy
  url: https://ai.utoronto.ca/
- group: build
  title: ''
  type: AITooling
  url: https://its.utoronto.ca/ai/
- group: other
  title: ''
  type: OpenData
  url: https://data.utoronto.ca/
- group: docs
  title: ''
  type: Documentation
  url: https://easi.its.utoronto.ca/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.utoronto.ca/privacy
- group: operate
  title: ''
  type: Status
  url: https://www.utoronto.ca/campus-status
- group: company
  title: ''
  type: Blog
  url: https://www.utoronto.ca/news
- group: operate
  title: ''
  type: Support
  url: https://www.utoronto.ca/contacts
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/utoronto
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/utlib
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/university-of-toronto/
- group: auth
  href: https://artifacts.apis.io/university-of-toronto/security/university-of-toronto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/university-of-toronto-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-toronto/plans/university-of-toronto-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/university-of-toronto-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/university-of-toronto/rate-limits/university-of-toronto-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/university-of-toronto-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-toronto/finops/university-of-toronto-finops.yml
  title: ''
  type: FinOps
  url: finops/university-of-toronto-finops.yml
- group: other
  href: https://artifacts.apis.io/university-of-toronto/review.yml
  title: ''
  type: Review
  url: review.yml
- group: design
  href: https://artifacts.apis.io/university-of-toronto/conformance/university-of-toronto-conformance.yml
  title: ''
  type: Conformance
  url: conformance/university-of-toronto-conformance.yml
- group: design
  href: https://artifacts.apis.io/university-of-toronto/lifecycle/university-of-toronto-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/university-of-toronto-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/university-of-toronto/vocabulary/university-of-toronto-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/university-of-toronto-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/university-of-toronto/rules/university-of-toronto-rules.yml
  title: ''
  type: Rules
  url: rules/university-of-toronto-rules.yml
- group: docs
  href: https://artifacts.apis.io/university-of-toronto/json-schema/ttb-course.json
  title: ''
  type: JSONSchema
  url: json-schema/ttb-course.json
- group: design
  href: https://artifacts.apis.io/university-of-toronto/json-ld/university-of-toronto-timetable-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/university-of-toronto-timetable-context.jsonld
- group: build
  href: https://artifacts.apis.io/university-of-toronto/examples/index.yml
  title: ''
  type: Examples
  url: examples/index.yml
- group: other
  href: https://artifacts.apis.io/university-of-toronto/privacy/university-of-toronto-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/university-of-toronto-privacy-policy.yml
coverage:
  checked: '2026-12-11'
  detail: Documentation is JavaScript-rendered and no OpenAPI/AsyncAPI/GraphQL spec could be retrieved; all probe URLs returned 404.
  evidence:
  - status: 404
    url: https://api.easi.utoronto.ca/openapi.json
  - status: 404
    url: https://api.easi.utoronto.ca/openapi.yaml
  - status: 404
    url: https://api.easi.utoronto.ca/swagger.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-06-03'
description: 'The University of Toronto is Canada''s largest public research university, operating three campuses (St. George, Mississauga, Scarborough) and ranked in the QS World University Rankings top 25. Like almost every institution its size it is a federation of buyers rather than a producer of APIs, and this profile is deliberate about which side of that line each surface falls on. Two surfaces are genuinely institution-operated, both on utoronto.ca: the Timetable Builder API at api.easi.utoronto.ca, run by Enterprise Applications and Solutions Integration (EASI) within U of T Information Technology Services, which serves live course, section, meeting-time, enrolment and building data across all divisions with no credential required; and the UTORauth Shibboleth identity provider, which publishes SAML 2.0 metadata registered in the Canadian Access Federation with the REFEDS Research & Scholarship entity category and SIRTFI assurance. Everything else that looks like a University of
  Toronto API is a vendor or consortium contract running under the University''s name — TSpace now lives on Scholaris, the OCUL-operated DSpace service, and its OAI-PMH and REST endpoints are the platform''s engineering, not U of T''s; the U of T Dataverse is a collection inside Borealis. Those relationships are recorded here as tenant surfaces because the data is the University''s even though the contract is not. There is no developer portal, no API documentation, no terms of use for any API, no versioning scheme, no status page and no support channel for developers. The University does publish an llms.txt at its web root, which is more agent-facing provision than most of the cohort makes.'
examples:
- key_count: 2
  name: Ttb Current Session Response
  slug: ttb-current-session-response
- key_count: 2
  name: Ttb Gateway 404 Response
  slug: ttb-gateway-404-response
- key_count: 2
  name: Ttb Matching Divisions Response
  slug: ttb-matching-divisions-response
- key_count: 2
  name: Ttb No Results Response
  slug: ttb-no-results-response
- key_count: 15
  name: Ttb Pageable Courses Request
  slug: ttb-pageable-courses-request
- key_count: 3
  name: Ttb Pageable Courses Response
  slug: ttb-pageable-courses-response
- key_count: 3
  name: Ttb Reference Data Response
  slug: ttb-reference-data-response
finops:
- has_sources: true
  method: generated
  name: University of Toronto Finops
  primary_unit: ''
  service_category: Education
  slug: university-of-toronto-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/university-of-toronto.png
json_schemas:
- name: University of Toronto Timetable Builder — Course Search Request
  property_count: 15
  slug: ttb-course-search
- name: University of Toronto Timetable Builder — Course
  property_count: 8
  slug: ttb-course
- name: University of Toronto Timetable Builder — Meeting Time
  property_count: 6
  slug: ttb-meeting-time
- name: University of Toronto Timetable Builder — Section
  property_count: 19
  slug: ttb-section
- name: ApplicationStatus
  property_count: 2
  slug: university-of-toronto-application-status
- name: Course
  property_count: 8
  slug: university-of-toronto-course
- name: CourseSearch
  property_count: 15
  slug: university-of-toronto-course-search
- name: OptionListEnvelope
  property_count: 2
  slug: university-of-toronto-option-list-envelope
- name: PageableCourseEnvelope
  property_count: 2
  slug: university-of-toronto-pageable-course-envelope
- name: ReferenceDataEnvelope
  property_count: 2
  slug: university-of-toronto-reference-data-envelope
jsonld:
- class_count: 10
  name: University Of Toronto Context
  property_count: 4
  slug: university-of-toronto-context
- class_count: 14
  name: University Of Toronto Timetable Context
  property_count: 8
  slug: university-of-toronto-timetable-context
layout: provider
modified: '2026-10-06'
name: University of Toronto
nav: Providers
network: true
overview: 'University of Toronto is listed with 6 APIs on the [APIs.io](https://apis.io/) network, including Courses API, Reference Data API, and 4 more. Tagged areas include University, Higher Education, Education, Canada, and U15.


  The University of Toronto catalog on APIs.io includes 2 JSON-LD contexts and 1 Spectral governance ruleset.


  University of Toronto''s developer surface includes documentation, status page, engineering blog, support, code examples, and 40 more developer resources.'
plans:
- name: University of Toronto Plans Pricing
  plan_count: 2
  slug: university-of-toronto-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 1
  name: University of Toronto Rate Limits
  slug: university-of-toronto-rate-limits
rules:
- authorship: derived
  effective_rule_count: 1
  extends: []
  name: University of Toronto API Rules
  rule_count: 1
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 2
  slug: university-of-toronto-rules
score:
  band: thin
  composite: 31.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.25
      facet: regulatory
      mean: 18.4
      score: 16.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.8
  coverage:
    artifact_dirs: 32
    catalog_earned: 65.3
    catalog_earned_first_party: 16.0
    catalog_gap: 49.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 29.8
    contract_governance: 29.5
    contract_quality: 29.1
    developer_ergonomics: 25.0
    discoverability: 69.6
    operational_transparency: 31.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 31.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 16.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/university-of-toronto/university-of-toronto-2026-06-20T200245.png
security:
- kind: authentication
  name: University of Toronto Authentication
  slug: university-of-toronto-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: University of Toronto Domain Security
  slug: university-of-toronto-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: university-of-toronto-search-courses
  slug: university-of-toronto-search-courses
  url: https://artifacts.apis.io/university-of-toronto/skills/university-of-toronto-search-courses.md
slug: university-of-toronto
tags:
- University
- Higher Education
- Education
- Canada
- U15
- Research
- Course Catalog
- Identity Federation
- Research Data
- Institutional Repository
- Library
- Public Research University
website: https://www.utoronto.ca/
---
