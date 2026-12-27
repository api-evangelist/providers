---
access_model:
  confidence: high
  label: Free · no key, no registration
  onboarding: unknown
  pricing: free
  public: true
  source:
  - authentication
  - plans
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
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
  score: 45.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Brown University Agentic Access
  operation_count: 8
  slug: brown-agentic-access
  summary_line: 8 operations
api_count: 2
apis:
- description: Brown's Shibboleth identity provider, and the strongest machine-readable contract in this profile. Brown self-publishes signed per-entity SAML metadata at the entityID itself — uncommon; most institut
  name: Brown University Identity Provider (Shibboleth / SAML 2.0)
  slug: idp
- description: Brown University Library's discovery layer. search.library.brown.edu redirects to bruknow.library.brown.edu/discovery/search?vid=01BU_INST:BROWN, an Ex Libris Primo VE instance. Brown's catalog data a
  name: BruKnow Library Discovery (Ex Libris Primo VE tenant)
  slug: bruknow
- description: Brown's course search and registration front end. It exposes a live, public, keyless JSON API at cab.brown.edu/api/ — a POST interface with page=fose routes for search and details that returned 393 co
  name: Courses@Brown (Leepfrog CourseLeaf tenant)
  slug: cab
- description: The university's academic catalog of programs, concentrations and requirements, on the same vendor as Courses@Brown but a separate deployment. Human-readable; no public JSON interface was found on it.
  name: Brown University Bulletin (Leepfrog CourseLeaf CAT tenant)
  slug: bulletin
- description: Brown's university-wide events calendar, serving a public JSON feed at /live/json/events (3,128,496 bytes on 2026-08-30) and an iCalendar feed at /live/ical/events (2,101,266 bytes, RFC 5545, PRODID /
  name: Events@Brown (LiveWhale Calendar tenant)
  slug: events
- baseURL: https://repository.library.brown.edu/api/
  baseurl_source: declared
  conformant_ops: 2
  description: Repository collections and their membership.
  name: Brown University Collections API
  slug: brown-collections-api
- baseURL: https://repository.library.brown.edu/api/
  baseurl_source: declared
  conformant_ops: 1
  description: The API root link index.
  name: Brown University Discovery API
  slug: brown-discovery-api
- baseURL: https://repository.library.brown.edu/api/
  baseurl_source: declared
  description: IIIF Image API 2.x — image information and derivative delivery.
  name: Brown University IIIF Image API
  slug: brown-iiif-image-api
- baseURL: https://repository.library.brown.edu/api/
  baseurl_source: declared
  description: IIIF Presentation API 2.x — manifests describing an object's structure and metadata.
  name: Brown University IIIF Presentation API
  slug: brown-iiif-presentation-api
- baseURL: https://repository.library.brown.edu/api/
  baseurl_source: declared
  conformant_ops: 1
  description: Metadata for a single repository object, addressed by PID.
  name: Brown University Items API
  slug: brown-items-api
- baseURL: https://repository.library.brown.edu/api/
  baseurl_source: declared
  description: Solr-backed search across public BDR objects.
  name: Brown University Search API
  slug: brown-search-api
artifact_total: 44
common:
- group: agent
  href: https://artifacts.apis.io/brown/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/brown/agentic-access/brown-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/brown-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/brown/rules/brown-rules.yml
  title: ''
  type: Spectral
  url: rules/brown-rules.yml
- group: design
  href: https://artifacts.apis.io/brown/vocabulary/brown-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/brown-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/brown/data-model/brown-data-model.yml
  title: ''
  type: DataModel
  url: data-model/brown-data-model.yml
- group: design
  href: https://artifacts.apis.io/brown/errors/brown-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/brown-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/brown/llms/brown-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/brown-llms.txt
- group: agent
  href: https://artifacts.apis.io/brown/well-known/brown-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/brown-well-known.yml
- group: other
  href: https://artifacts.apis.io/brown/hosts/brown-hosts.yml
  title: ''
  type: Hosts
  url: hosts/brown-hosts.yml
- group: build
  href: https://artifacts.apis.io/brown/integrations/brown-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/brown-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/brown/vendors/brown-vendors.yml
  title: ''
  type: Vendors
  url: vendors/brown-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.brown.edu/news/2020-05-01/trust
- group: operate
  title: ''
  type: StatusPage
  url: https://status.brown.edu/
- group: build
  title: ''
  type: SDKs
  url: https://www.brown.edu/academics/libraries
- group: other
  title: ''
  type: Leadership
  url: https://www.brown.edu/index%2Ephp/about/leadership
- group: company
  title: ''
  type: Website
  url: https://www.brown.edu
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Brown-University-Library
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/brown-ccv
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/Brown-University-Library/bdr_api_documentation/wiki
- group: docs
  title: ''
  type: APIReference
  url: https://repository.library.brown.edu/studio/api-docs/
- group: other
  title: ''
  type: ResearchRepository
  url: https://repository.library.brown.edu/studio/
- group: other
  title: ''
  type: IdentityFederation
  url: https://sso.brown.edu/idp/shibboleth
- group: build
  title: ''
  type: LibraryCatalog
  url: https://bruknow.library.brown.edu/discovery/search?vid=01BU_INST:BROWN
- group: learn
  title: ''
  type: CourseCatalog
  url: https://cab.brown.edu/
- group: other
  title: ''
  type: ResearchComputing
  url: https://ccv.brown.edu/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ccv.brown.edu/documentation
- group: other
  title: ''
  type: AIPolicy
  url: https://provost.brown.edu/committees-and-reports/generative-ai-teaching-and-learning-gaitl-committee-charge
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policy.brown.edu/policy/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://policy.brown.edu/policy/acceptable-use-it-resources
- group: operate
  title: ''
  type: Support
  url: https://ithelp.brown.edu/
- group: company
  title: ''
  type: Blog
  url: https://www.brown.edu/news
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/brown-university/
- group: docs
  href: https://artifacts.apis.io/brown/openapi/_ae-authored/brown-bdr-api-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_ae-authored/brown-bdr-api-openapi.yml
- group: docs
  href: https://artifacts.apis.io/brown/openapi/_ae-authored/brown-bdr-iiif-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_ae-authored/brown-bdr-iiif-openapi.yml
- group: docs
  href: https://artifacts.apis.io/brown/json-schema/brown-bdr-searchresponse.json
  title: ''
  type: JSONSchema
  url: json-schema/brown-bdr-searchresponse.json
- group: build
  href: https://artifacts.apis.io/brown/examples/bdr-item.json
  title: ''
  type: Examples
  url: examples/bdr-item.json
- group: design
  href: https://artifacts.apis.io/brown/errors/brown-bdr-errors.yml
  title: ''
  type: Errors
  url: errors/brown-bdr-errors.yml
- group: design
  href: https://artifacts.apis.io/brown/vocabulary/brown-bdr-field-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/brown-bdr-field-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/brown/rules/brown-bdr-spectral-ruleset.yml
  title: ''
  type: Rules
  url: rules/brown-bdr-spectral-ruleset.yml
- group: design
  href: https://artifacts.apis.io/brown/lifecycle/brown-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/brown-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/brown/conformance/brown-conformance.yml
  title: ''
  type: Conformance
  url: conformance/brown-conformance.yml
- group: other
  href: https://artifacts.apis.io/brown/identity-federation/brown-identity-federation.yml
  title: ''
  type: IdentityFederation
  url: identity-federation/brown-identity-federation.yml
- group: design
  href: https://artifacts.apis.io/brown/json-ld/brown-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/brown-context.jsonld
- group: auth
  href: https://artifacts.apis.io/brown/security/brown-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brown-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/brown/plans/brown-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/brown-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/brown/rate-limits/brown-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/brown-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/brown/finops/brown-finops.yml
  title: ''
  type: FinOps
  url: finops/brown-finops.yml
- group: other
  href: https://artifacts.apis.io/brown/review.yml
  title: ''
  type: Review
  url: review.yml
- group: commercial
  href: https://artifacts.apis.io/brown/terms/brown-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/brown-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/brown/privacy/brown-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/brown-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/brown/eligibility/brown-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/brown-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/brown-university-library/skill_upgrade_django_and_python
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/brown-university-library/skill_tomlize_files
coverage:
  checked: '2026-12-07'
  detail: All attempted spec URLs on api.brown.edu and docs.ccv.brown.edu returned redirects or empty responses, with no OpenAPI, AsyncAPI, GraphQL, or MCP spec found.
  evidence:
  - status: 0
    url: https://api.brown.edu/openapi.json
  - status: 307
    url: https://docs.ccv.brown.edu/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-06-03'
description: 'Brown University is a private Ivy League research university in Providence, Rhode Island. Its genuinely institution-operated programmable footprint is narrow, real, and concentrated entirely in the Brown University Library. Three surfaces survive an operator check: the Brown Digital Repository (BDR) REST API, the BDR''s IIIF Image and Presentation services, and a Shibboleth SAML 2.0 identity provider. All three sit under brown.edu, and the identity provider resolves into Brown''s own ARIN allocation (BROWN-UNIV, 128.148.252.0/24) behind a Brown-procured InCommon OV certificate, so the attribution is settled by address ownership rather than by hostname. The BDR API is the substantive find: a public, keyless, Solr-backed API over 1,147,400 objects, documented by Brown Library staff in the wiki of Brown''s own GitHub repository, with 11,622 objects exposing DataCite DOIs on Brown''s prefix 10.26300. It is more than most universities in this cohort operate. It is also unversioned,
  sends no CORS headers, returns nine-byte text/html bodies on failure, silently caps results at 500 rows, and answers malformed queries with HTTP 200 and an empty result set rather than the 400 its own documentation promises. There is no OAI-PMH endpoint on any probed path — an absence worth stating, because reviewers assume an institutional repository has one. Everything else that looks like a Brown API is a vendor platform running under a Brown hostname and is recorded here as a tenant relationship, not as a Brown contract: library discovery is Ex Libris Primo VE (bruknow.library.brown.edu terminates on Ex Libris (USA) Inc address space), the course catalog and bulletin are Leepfrog CourseLeaf (cab.brown.edu and bulletin.brown.edu CNAME to courseleaf.com), and the events calendar is LiveWhale (events.brown.edu CNAMEs to lwcal.com). Two of those tenant platforms expose genuinely useful public JSON — Courses@Brown returns full section, meeting-time and instructor data with no key, and Events@Brown
  serves a 3MB JSON feed and an iCal feed — but that engineering is the vendor''s. No central developer portal, no open data portal, and no institution-operated course or registrar API exist; the one that did, the student-built api.students.brown.edu, has been 404 since before this profile was first written.'
examples:
- key_count: 12
  name: Bdr Api Root
  slug: bdr-api-root
- key_count: 12
  name: Bdr Collections Top Level
  slug: bdr-collections-top-level
- key_count: 12
  name: Bdr Iiif Image Info
  slug: bdr-iiif-image-info
- key_count: 12
  name: Bdr Iiif Presentation Manifest
  slug: bdr-iiif-presentation-manifest
- key_count: 12
  name: Bdr Item
  slug: bdr-item
- key_count: 12
  name: Bdr Search Filtered
  slug: bdr-search-filtered
- key_count: 12
  name: Bdr Search Malformed Query
  slug: bdr-search-malformed-query
finops:
- has_sources: true
  method: generated
  name: Brown University Finops
  primary_unit: ''
  service_category: Education
  slug: brown-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/brown.png
json_schemas:
- name: ApiRoot
  property_count: 2
  slug: brown-api-root
- name: ApiRoot
  property_count: 2
  slug: brown-bdr-apiroot
- name: Collection
  property_count: 4
  slug: brown-bdr-collection
- name: CollectionList
  property_count: 1
  slug: brown-bdr-collectionlist
- name: CollectionRef
  property_count: 9
  slug: brown-bdr-collectionref
- name: Document
  property_count: 5
  slug: brown-bdr-document
- name: ImageInfo
  property_count: 7
  slug: brown-bdr-imageinfo
- name: Item
  property_count: 11
  slug: brown-bdr-item
- name: ItemLinks
  property_count: 4
  slug: brown-bdr-itemlinks
- name: Manifest
  property_count: 6
  slug: brown-bdr-manifest
- name: Relations
  property_count: 13
  slug: brown-bdr-relations
- name: SearchResponse
  property_count: 3
  slug: brown-bdr-searchresponse
- name: CollectionList
  property_count: 1
  slug: brown-collection-list
- name: Collection
  property_count: 4
  slug: brown-collection
- name: Item
  property_count: 11
  slug: brown-item
- name: Manifest
  property_count: 6
  slug: brown-manifest
jsonld:
- class_count: 18
  name: Brown Context
  property_count: 7
  slug: brown-context
layout: provider
modified: '2026-09-16'
name: Brown University
nav: Providers
network: true
overview: 'Brown University publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Collections API, Discovery API, IIIF Image API, and 8 more. Tagged areas include Education, Higher Education, University, United States, and Ivy League.


  The Brown University catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Brown University''s developer surface includes documentation, API reference, support, engineering blog, code examples, and 48 more developer resources.'
plans:
- name: Brown University Plans Pricing
  plan_count: 2
  slug: brown-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 3
  name: Brown University Rate Limits
  slug: brown-rate-limits
rules:
- authorship: generated
  effective_rule_count: 0
  extends: []
  name: Brown University — bdr lint report rules
  rule_count: 0
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 0
  slug: brown-bdr-lint-report
- authorship: derived
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Brown University — bdr rules
  rule_count: 10
  severity_counts:
    error: 6
    hint: 0
    info: 1
    warn: 3
  slug: brown-bdr-spectral-ruleset
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Brown University API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: brown-rules
score:
  band: thin
  composite: 36.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 18.4
      score: 23.3
      weight: 0.15
    base: 35.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.37
  coverage:
    artifact_dirs: 34
    catalog_earned: 64.8
    catalog_earned_first_party: 0.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 22.0
    contract_quality: 32.2
    developer_ergonomics: 31.9
    discoverability: 75.0
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 36.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 9
      marker_coverage: 100.0
      total: 9
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/brown/brown-2026-06-20T173721.png
security:
- kind: authentication
  name: Brown University Authentication
  slug: brown-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Brown University Domain Security
  slug: brown-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: brown
tags:
- Education
- Higher Education
- University
- United States
- Ivy League
- Research
- Research Repository
- Digital Repository
- Library
- IIIF
- Identity Federation
- Course Catalog
- Research Computing
website: https://www.brown.edu
---
