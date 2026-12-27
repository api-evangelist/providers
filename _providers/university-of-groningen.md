---
access_model:
  confidence: high
  label: Free and keyless where public; institutional affiliation where not
  onboarding: unknown
  pricing: free
  public: true
  source:
  - probed
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
  score: 31.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: University of Groningen Agentic Access
  operation_count: 10
  slug: university-of-groningen-agentic-access
  summary_line: 10 operations
api_count: 2
apis:
- description: 'The University runs its own SAML 2.0 identity provider and publishes signed federation metadata at signon.rug.nl for entityID https://signon.rug.nl/nidp/saml2/metadata. Verified live 2026-08-30: 25KB '
  name: University of Groningen Identity Provider (SURFconext / eduGAIN)
  slug: identity-provider
- description: 'The Elsevier Pure web service deployed on the University''s CRIS host. Probed 2026-08-30: pure.rug.nl/ws/api redirects to /ws/api/documentation/index.html, whose rel=canonical is https://api.elsevierpu'
  name: University of Groningen Research Portal (Pure) REST API
  slug: pure-ws-api
- description: The University's default repository for research data and software is a collection inside DataverseNL, the shared national Dataverse installation that DANS and SURF operate at dataverse.nl — a host th
  name: University of Groningen research data collection on DataverseNL
  slug: dataversenl-collection
- description: Library discovery runs on OCLC WorldCat Discovery at rug.on.worldcat.org, a tenant instance on OCLC's platform rather than a catalog interface the University operates. Verified live 2026-08-30. Any Wo
  name: University of Groningen Library discovery (OCLC WorldCat)
  slug: worldcat-discovery
- baseURL: https://ocasys.rug.nl/api
  baseurl_source: declared
  conformant_ops: 1
  description: Which academic years the catalog holds and when the next one starts.
  name: University of Groningen Academic Years API
  slug: university-of-groningen-academic-years-api
- baseURL: https://ocasys.rug.nl/api
  baseurl_source: declared
  description: Course search and full course descriptions.
  name: University of Groningen Courses API
  slug: university-of-groningen-courses-api
- baseURL: https://pure.rug.nl/ws/oai
  baseurl_source: declared
  description: The six verbs of the Open Archives Initiative Protocol for Metadata Harvesting 2.0.
  name: University of Groningen OAI PMH API
  slug: university-of-groningen-oai-pmh-api
- baseURL: https://ocasys.rug.nl/api
  baseurl_source: declared
  description: Controlled vocabularies used by course and programme records.
  name: University of Groningen Option Lists API
  slug: university-of-groningen-option-lists-api
- baseURL: https://ocasys.rug.nl/api
  baseurl_source: declared
  conformant_ops: 1
  description: Faculties and departments used to scope courses and programmes.
  name: University of Groningen Organization API
  slug: university-of-groningen-organization-api
- baseURL: https://ocasys.rug.nl/api
  baseurl_source: declared
  description: Degree-programme search.
  name: University of Groningen Programmes API
  slug: university-of-groningen-programmes-api
artifact_total: 34
common:
- group: agent
  href: https://artifacts.apis.io/university-of-groningen/agentic-access/university-of-groningen-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/university-of-groningen-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/university-of-groningen/rules/university-of-groningen-rules.yml
  title: ''
  type: Spectral
  url: rules/university-of-groningen-rules.yml
- group: design
  href: https://artifacts.apis.io/university-of-groningen/rules/university-of-groningen-course-catalog-rules.yml
  title: ''
  type: Spectral
  url: rules/university-of-groningen-course-catalog-rules.yml
- group: design
  href: https://artifacts.apis.io/university-of-groningen/json-ld/university-of-groningen-course-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/university-of-groningen-course-context.jsonld
- group: design
  href: https://artifacts.apis.io/university-of-groningen/json-ld/university-of-groningen-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/university-of-groningen-context.jsonld
- group: design
  href: https://artifacts.apis.io/university-of-groningen/vocabulary/university-of-groningen-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/university-of-groningen-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/university-of-groningen/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/university-of-groningen/data-model/university-of-groningen-data-model.yml
  title: ''
  type: DataModel
  url: data-model/university-of-groningen-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://www.rug.nl/about-ug/policy-and-strategy/privacy-and-security-at-the-ug/responsible-disclosure
- group: design
  href: https://artifacts.apis.io/university-of-groningen/errors/university-of-groningen-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/university-of-groningen-problem-types.yml
- group: design
  href: https://artifacts.apis.io/university-of-groningen/conformance/university-of-groningen-conformance.yml
  title: ''
  type: Conformance
  url: conformance/university-of-groningen-conformance.yml
- group: auth
  href: https://artifacts.apis.io/university-of-groningen/well-known/university-of-groningen-wiki-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/university-of-groningen-wiki-security.txt
- group: auth
  href: https://artifacts.apis.io/university-of-groningen/well-known/university-of-groningen-signon-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/university-of-groningen-signon-security.txt
- group: auth
  href: https://artifacts.apis.io/university-of-groningen/well-known/university-of-groningen-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/university-of-groningen-security.txt
- group: agent
  href: https://artifacts.apis.io/university-of-groningen/well-known/university-of-groningen-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/university-of-groningen-well-known.yml
- group: other
  href: https://artifacts.apis.io/university-of-groningen/hosts/university-of-groningen-hosts.yml
  title: ''
  type: Hosts
  url: hosts/university-of-groningen-hosts.yml
- group: build
  href: https://artifacts.apis.io/university-of-groningen/integrations/university-of-groningen-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/university-of-groningen-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/university-of-groningen/vendors/university-of-groningen-vendors.yml
  title: ''
  type: Vendors
  url: vendors/university-of-groningen-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.rug.nl/news/
- group: other
  href: https://artifacts.apis.io/university-of-groningen/capabilities/university-of-groningen-capability-edges.yml
  title: University of Groningen Business Capability Map
  type: CapabilityMap
  url: capabilities/university-of-groningen-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.rug.nl/
- group: learn
  title: ''
  type: CourseCatalog
  url: https://ocasys.rug.nl/
- group: other
  title: ''
  type: IdentityFederation
  url: https://signon.rug.nl/nidp/saml2/metadata
- group: other
  title: ''
  type: ResearchRepository
  url: https://research.rug.nl/
- group: other
  title: ''
  type: ResearchRepository
  url: https://www.rug.nl/digital-competence-centre/research-data/archive-and-publish/dataversenl
- group: build
  title: ''
  type: LibraryCatalog
  url: https://rug.on.worldcat.org/discovery
- group: other
  title: ''
  type: ResearchComputing
  url: https://www.rug.nl/society-business/center-for-information-technology/research/services/hpc/habrok
- group: docs
  title: ''
  type: Documentation
  url: https://wiki.hpc.rug.nl/
- group: other
  title: ''
  type: OpenData
  url: https://www.rug.nl/digital-competence-centre/research-data/archive-and-publish/open-data
- group: other
  title: ''
  type: AIPolicy
  url: https://www.rug.nl/cit/services/ai-office/beleid-en-regelgeving/
- group: build
  title: ''
  type: AITooling
  url: https://www.rug.nl/cit/services/ai-office/ai-oplossingen/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rijksuniversiteit-groningen
- group: build
  title: ''
  type: GitHub
  url: https://github.com/rug-cit-hpc
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/rijksuniversiteit-groningen/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/univgroningen
- group: company
  title: ''
  type: Blog
  url: https://www.rug.nl/about-ug/latest-news/news/latest-rug-news!rss
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rug.nl/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rug.nl/info/disclaimer-copyright
- group: operate
  title: ''
  type: Support
  url: https://www.rug.nl/society-business/center-for-information-technology/support/
- group: auth
  title: ''
  type: SecurityDisclosure
  url: https://www.rug.nl/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/university-of-groningen/authentication/university-of-groningen-authentication.yml
  title: ''
  type: Authentication
  url: authentication/university-of-groningen-authentication.yml
- group: design
  href: https://artifacts.apis.io/university-of-groningen/conformance/university-of-groningen-education-standards-conformance.yml
  title: ''
  type: Conformance
  url: conformance/university-of-groningen-education-standards-conformance.yml
- group: design
  href: https://artifacts.apis.io/university-of-groningen/errors/university-of-groningen-errors.yml
  title: ''
  type: Errors
  url: errors/university-of-groningen-errors.yml
- group: design
  href: https://artifacts.apis.io/university-of-groningen/vocabulary/university-of-groningen-course-catalog-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/university-of-groningen-course-catalog-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/university-of-groningen/security/university-of-groningen-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/university-of-groningen-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/university-of-groningen/security/university-of-groningen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/university-of-groningen-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-groningen/plans/university-of-groningen-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/university-of-groningen-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/university-of-groningen/rate-limits/university-of-groningen-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/university-of-groningen-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-groningen/finops/university-of-groningen-finops.yml
  title: ''
  type: FinOps
  url: finops/university-of-groningen-finops.yml
- group: other
  href: https://artifacts.apis.io/university-of-groningen/review.yml
  title: ''
  type: Review
  url: review.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-groningen/terms/university-of-groningen-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/university-of-groningen-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/university-of-groningen/privacy/university-of-groningen-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/university-of-groningen-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-groningen/data-license/university-of-groningen-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/university-of-groningen-data-license.yml
coverage:
  checked: '2026-12-11'
  detail: Provider documentation pages exist but no machine-readable OpenAPI/AsyncAPI/GraphQL spec was found.
  evidence:
  - status: 200
    url: https://wiki.hpc.rug.nl/api-docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-06-03'
description: 'The University of Groningen (Rijksuniversiteit Groningen, RUG/UG) is a public research university in Groningen, the Netherlands, founded in 1614. Measured honestly, it runs no API programme: there is no developer portal, no api.rug.nl, no status page, no published versioning or deprecation policy, and no first-party OpenAPI anywhere on its estate — api.rug.nl, data.rug.nl, developer.rug.nl and status.rug.nl do not resolve at all. What it does operate, on its own domain, is a small set of real programmable surfaces: the Ocasys course and degree-programme catalog, whose JSON backend at ocasys.rug.nl/api answers unauthenticated course search, full course records, programme search, faculties and controlled option lists, and emits RFC 9457 problem details on error; a keyless OAI-PMH 2.0 endpoint at pure.rug.nl/ws/oai serving 1,521,703 identifiers across six metadata profiles including OpenAIRE CERIF 1.2 with resolvable ORCID iDs; and its own SAML 2.0 identity provider at signon.rug.nl,
  registered in eduGAIN through SURFconext. Everything else that looks like a University of Groningen API is a purchase. The CRIS is Elsevier Pure, research data lives in a collection inside the shared national DataverseNL installation that DANS and SURF operate, and library discovery is OCLC WorldCat. Those are recorded here as tenant relationships, not as the University''s engineering.'
examples:
- key_count: 7
  name: University of Groningen Ocasys Course Search Example
  slug: university-of-groningen-ocasys-course-search-example
- key_count: 7
  name: University of Groningen Ocasys Faculties Example
  slug: university-of-groningen-ocasys-faculties-example
- key_count: 7
  name: University of Groningen Ocasys Get Course Example
  slug: university-of-groningen-ocasys-get-course-example
- key_count: 7
  name: University of Groningen Ocasys Problem Detail Example
  slug: university-of-groningen-ocasys-problem-detail-example
- key_count: 7
  name: University of Groningen Ocasys Program Search Example
  slug: university-of-groningen-ocasys-program-search-example
finops:
- has_sources: true
  method: generated
  name: University of Groningen Finops
  primary_unit: ''
  service_category: Education
  slug: university-of-groningen-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/university-of-groningen.png
json_schemas:
- name: AcademicYear
  property_count: 3
  slug: university-of-groningen-academic-year
- name: Course
  property_count: 25
  slug: university-of-groningen-course
- name: CourseSummary
  property_count: 7
  slug: university-of-groningen-course-summary
- name: Ocasys Course
  property_count: 30
  slug: university-of-groningen-ocasys-course
- name: Ocasys Degree Programme
  property_count: 14
  slug: university-of-groningen-ocasys-program
- name: Option
  property_count: 7
  slug: university-of-groningen-option
- name: OrganizationalUnit
  property_count: 6
  slug: university-of-groningen-organizational-unit
- name: Program
  property_count: 14
  slug: university-of-groningen-program
jsonld:
- class_count: 8
  name: University Of Groningen Context
  property_count: 48
  slug: university-of-groningen-context
- class_count: 17
  name: University Of Groningen Course Context
  property_count: 4
  slug: university-of-groningen-course-context
layout: provider
modified: '2026-08-30'
name: University of Groningen
nav: Providers
network: true
overview: 'University of Groningen publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Academic Years API, Courses API, OAI PMH API, and 7 more. Tagged areas include Education, Higher Education, University, Netherlands, and Europe.


  The University of Groningen catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  University of Groningen''s developer surface includes documentation, GitHub presence, engineering blog, support, authentication, and 48 more developer resources.'
plans:
- name: University of Groningen Plans Pricing
  plan_count: 2
  slug: university-of-groningen-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 1
  name: University of Groningen Rate Limits
  slug: university-of-groningen-rate-limits
rules:
- authorship: derived
  effective_rule_count: 9
  extends: []
  name: University of Groningen — course catalog rules
  rule_count: 9
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 5
  slug: university-of-groningen-course-catalog-rules
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: University of Groningen API Rules
  rule_count: 59
  severity_counts:
    error: 54
    hint: 0
    info: 3
    warn: 2
  slug: university-of-groningen-rules
score:
  band: developing
  composite: 47.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 18.4
      score: 38.9
      weight: 0.15
    base: 44.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.82
  coverage:
    artifact_dirs: 32
    catalog_earned: 70.0
    catalog_earned_first_party: 0.0
    catalog_gap: 45.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 31.9
    contract_governance: 31.8
    contract_quality: 69.5
    developer_ergonomics: 34.2
    discoverability: 78.6
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  previous_composite: 47.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 38.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/university-of-groningen/university-of-groningen-2026-06-20T200155.png
security:
- kind: authentication
  name: University of Groningen Authentication
  slug: university-of-groningen-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: University of Groningen Domain Security
  slug: university-of-groningen-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: University of Groningen Vulnerability Disclosure
  slug: university-of-groningen-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: university-of-groningen
tags:
- Education
- Higher Education
- University
- Netherlands
- Europe
- Research
- Research Data
- Course Catalog
- Identity Federation
- OAI-PMH
- Library
- Metadata
- Open Data
website: https://www.rug.nl/
---
