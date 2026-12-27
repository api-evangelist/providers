---
access_model:
  confidence: high
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - openapi
  - plans
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.3
  scored_at: '2026-12-26'
api_count: 12
apis:
- baseURL: https://api.wisc.edu
  baseurl_source: declared
  description: Campus location, building and room reference data. 3 operations, OAuth 2.0 client credentials, maintained by the DoIT EBS/IBS API team (locations-api@doit.wisc.edu).
  name: Locations API
  slug: locations-api
- description: Institution-operated Shibboleth IdP at login.wisc.edu, machine-readable on two protocols and almost never catalogued for a university. https://login.wisc.edu/idp/shibboleth returns SAML 2.0 metadata (
  name: UW-Madison Identity Provider (Shibboleth)
  slug: identity-federation
- description: Live OAI-PMH 2.0 harvesting endpoint for MINDS@UW, UW-Madison's institutional repository. Confirmed with ?verb=Identify — repositoryName 'MINDS@UW', protocolVersion 2.0, adminEmail dspace-help@library
  name: MINDS@UW OAI-PMH Endpoint
  slug: minds-oai-pmh
- description: UW-Madison's curricular data model (v1.5), published as generated Javadoc-style reference documentation on the DoIT WAMS host. Verified live and genuinely institution-operated, but it is reference doc
  name: Curricular Data Model
  slug: curricular-data-model
- description: UW-Madison's learning management system runs on an Instructure Canvas tenant at canvas.wisc.edu, gated behind the institution's own Shibboleth IdP — an unauthenticated request 302-redirects to login.w
  name: Canvas LMS (tenant)
  slug: canvas-lms
- baseURL: https://api.wisc.edu
  baseurl_source: declared
  description: The Academic Units API from University of Wisconsin-Madison — 2 operation(s) for academic units.
  name: University of Wisconsin-Madison Academic Units API
  slug: university-of-wisconsin-madison-academic-units-api
- baseURL: https://api.wisc.edu
  baseurl_source: declared
  description: The academicAppointments API from University of Wisconsin-Madison — 1 operation(s) for academicappointments.
  name: University of Wisconsin-Madison Academic Appointments API
  slug: university-of-wisconsin-madison-academicappointments-api
- baseURL: https://api.wisc.edu
  baseurl_source: declared
  description: The addresses API from University of Wisconsin-Madison — 1 operation(s) for addresses.
  name: University of Wisconsin-Madison Addresses API
  slug: university-of-wisconsin-madison-addresses-api
- baseURL: https://api.wisc.edu
  baseurl_source: declared
  description: The affiliations API from University of Wisconsin-Madison — 1 operation(s) for affiliations.
  name: University of Wisconsin-Madison Affiliations API
  slug: university-of-wisconsin-madison-affiliations-api
- baseURL: https://public.enroll.wisc.edu/api/search/v1
  baseurl_source: contract
  description: The Aggregate API from University of Wisconsin-Madison — 1 operation(s) for aggregate.
  name: University of Wisconsin-Madison Aggregate API
  slug: university-of-wisconsin-madison-aggregate-api
- baseURL: https://api.wisc.edu
  baseurl_source: declared
  description: The Billing Batch Delete API from University of Wisconsin-Madison — 1 operation(s) for billing batch delete.
  name: University of Wisconsin-Madison Billing Batch Delete API
  slug: university-of-wisconsin-madison-billing-batch-delete-api
- baseURL: https://api.wisc.edu
  baseurl_source: declared
  description: The Billing Batch Information API from University of Wisconsin-Madison — 1 operation(s) for billing batch information.
  name: University of Wisconsin-Madison Billing Batch Information API
  slug: university-of-wisconsin-madison-billing-batch-information-api
- baseURL: https://api.wisc.edu
  baseurl_source: declared
  description: The Billing Batches API from University of Wisconsin-Madison — 1 operation(s) for billing batches.
  name: University of Wisconsin-Madison Billing Batches API
  slug: university-of-wisconsin-madison-billing-batches-api
- baseURL: https://api.wisc.edu
  baseurl_source: declared
  description: The BillingCustomers API from University of Wisconsin-Madison — 1 operation(s) for billingcustomers.
  name: University of Wisconsin-Madison Billing Customers API
  slug: university-of-wisconsin-madison-billingcustomers-api
- baseURL: https://api.wisc.edu
  baseurl_source: declared
  description: The Bulk Job Failed Results API from University of Wisconsin-Madison — 1 operation(s) for bulk job failed results.
  name: University of Wisconsin-Madison Bulk Job Failed Results API
  slug: university-of-wisconsin-madison-bulk-job-failed-results-api
- baseURL: https://api.wisc.edu
  baseurl_source: declared
  description: The Bulk Job Status API from University of Wisconsin-Madison — 1 operation(s) for bulk job status.
  name: University of Wisconsin-Madison Bulk Job Status API
  slug: university-of-wisconsin-madison-bulk-job-status-api
- baseURL: https://api.wisc.edu
  baseurl_source: declared
  description: The Bulkjob BillingTrans API from University of Wisconsin-Madison — 1 operation(s) for bulkjob billingtrans.
  name: University of Wisconsin-Madison Bulkjob BillingTrans API
  slug: university-of-wisconsin-madison-bulkjob-billingtrans-api
- baseURL: https://api.wisc.edu
  baseurl_source: declared
  description: The certificates API from University of Wisconsin-Madison — 2 operation(s) for certificates.
  name: University of Wisconsin-Madison Certificates API
  slug: university-of-wisconsin-madison-certificates-api
- baseURL: https://api.wisc.edu
  baseurl_source: declared
  description: The degrees API from University of Wisconsin-Madison — 1 operation(s) for degrees.
  name: University of Wisconsin-Madison Degrees API
  slug: university-of-wisconsin-madison-degrees-api
- baseURL: https://api.wisc.edu
  baseurl_source: declared
  description: The exports API from University of Wisconsin-Madison — 2 operation(s) for exports.
  name: University of Wisconsin-Madison Exports API
  slug: university-of-wisconsin-madison-exports-api
- baseURL: https://api.wisc.edu
  baseurl_source: declared
  description: The groups API from University of Wisconsin-Madison — 3 operation(s) for groups.
  name: University of Wisconsin-Madison Groups API
  slug: university-of-wisconsin-madison-groups-api
- baseURL: https://api.wisc.edu
  baseurl_source: declared
  description: The identifiers API from University of Wisconsin-Madison — 1 operation(s) for identifiers.
  name: University of Wisconsin-Madison Identifiers API
  slug: university-of-wisconsin-madison-identifiers-api
- baseURL: https://api.wisc.edu
  baseurl_source: declared
  description: The jobs API from University of Wisconsin-Madison — 5 operation(s) for jobs.
  name: University of Wisconsin-Madison Jobs API
  slug: university-of-wisconsin-madison-jobs-api
- baseURL: https://api.wisc.edu
  baseurl_source: declared
  description: The Journals API from University of Wisconsin-Madison — 4 operation(s) for journals.
  name: University of Wisconsin-Madison Journals API
  slug: university-of-wisconsin-madison-journals-api
- baseURL: https://api.wisc.edu
  baseurl_source: declared
  description: The members API from University of Wisconsin-Madison — 2 operation(s) for members.
  name: University of Wisconsin-Madison Members API
  slug: university-of-wisconsin-madison-members-api
- baseURL: https://api.wisc.edu
  baseurl_source: declared
  description: The names API from University of Wisconsin-Madison — 2 operation(s) for names.
  name: University of Wisconsin-Madison Names API
  slug: university-of-wisconsin-madison-names-api
- baseURL: https://api.wisc.edu
  baseurl_source: declared
  description: The organizationStructures API from University of Wisconsin-Madison — 2 operation(s) for organizationstructures.
  name: University of Wisconsin-Madison Organization Structures API
  slug: university-of-wisconsin-madison-organizationstructures-api
- baseURL: https://api.wisc.edu
  baseurl_source: declared
  description: The Other API from University of Wisconsin-Madison — 32 operation(s) for other.
  name: University of Wisconsin-Madison Other API
  slug: university-of-wisconsin-madison-other-api
- baseURL: https://api.wisc.edu
  baseurl_source: declared
  description: The people API from University of Wisconsin-Madison — 2 operation(s) for people.
  name: University of Wisconsin-Madison People API
  slug: university-of-wisconsin-madison-people-api
- baseURL: https://api.wisc.edu
  baseurl_source: declared
  description: The Research API from University of Wisconsin-Madison — 6 operation(s) for research.
  name: University of Wisconsin-Madison Research API
  slug: university-of-wisconsin-madison-research-api
- baseURL: https://api.wisc.edu
  baseurl_source: declared
  description: The Salary Structures API from University of Wisconsin-Madison — 2 operation(s) for salary structures.
  name: University of Wisconsin-Madison Salary Structures API
  slug: university-of-wisconsin-madison-salary-structures-api
- baseURL: https://api.wisc.edu
  baseurl_source: declared
  description: The socialSecurityNumbers API from University of Wisconsin-Madison — 1 operation(s) for socialsecuritynumbers.
  name: University of Wisconsin-Madison Social Security Numbers API
  slug: university-of-wisconsin-madison-socialsecuritynumbers-api
- baseURL: https://api.wisc.edu
  baseurl_source: declared
  description: The Standard Job Descriptions API from University of Wisconsin-Madison — 3 operation(s) for standard job descriptions.
  name: University of Wisconsin-Madison Standard Job Descriptions API
  slug: university-of-wisconsin-madison-standard-job-descriptions-api
- baseURL: https://api.wisc.edu
  baseurl_source: declared
  description: The Supervisory Organizations API from University of Wisconsin-Madison — 2 operation(s) for supervisory organizations.
  name: University of Wisconsin-Madison Supervisory Organizations API
  slug: university-of-wisconsin-madison-supervisory-organizations-api
- baseURL: https://public.enroll.wisc.edu/api/search/v1
  baseurl_source: contract
  description: The Terms API from University of Wisconsin-Madison — 1 operation(s) for terms.
  name: University of Wisconsin-Madison Terms API
  slug: university-of-wisconsin-madison-terms-api
- baseURL: https://api.wisc.edu
  baseurl_source: declared
  description: The Token API from University of Wisconsin-Madison — 1 operation(s) for token.
  name: University of Wisconsin-Madison Token API
  slug: university-of-wisconsin-madison-token-api
- baseURL: https://public.enroll.wisc.edu/api/search/v1
  baseurl_source: contract
  description: The UW Madison Public Course Search API API from University of Wisconsin-Madison — 1 operation(s) for uw madison public course search api.
  name: University of Wisconsin-Madison UW Madison Public Course Search API
  slug: university-of-wisconsin-madison-uw-madison-public-course-search-api-api
- baseURL: https://api.wisc.edu
  baseurl_source: declared
  description: The webhooks API from University of Wisconsin-Madison — 7 operation(s) for webhooks.
  name: University of Wisconsin-Madison Webhooks API
  slug: university-of-wisconsin-madison-webhooks-api
- baseURL: https://api.wisc.edu
  baseurl_source: declared
  description: The wiscard API from University of Wisconsin-Madison — 1 operation(s) for wiscard.
  name: University of Wisconsin-Madison Wiscard API
  slug: university-of-wisconsin-madison-wiscard-api
- baseURL: https://api.wisc.edu
  baseurl_source: declared
  description: The Worktags API from University of Wisconsin-Madison — 31 operation(s) for worktags.
  name: University of Wisconsin-Madison Worktags API
  slug: university-of-wisconsin-madison-worktags-api
- baseURL: https://api.wisc.edu
  baseurl_source: declared
  description: The Email Addresses API from University of Wisconsin-Madison — 1 operation(s) for email addresses.
  name: University of Wisconsin-Madison Email Addresses API
  slug: university-of-wisconsin-madison-email-addresses-api
- baseURL: https://api.wisc.edu
  baseurl_source: declared
  description: The Phone Numbers API from University of Wisconsin-Madison — 1 operation(s) for phone numbers.
  name: University of Wisconsin-Madison Phone Numbers API
  slug: university-of-wisconsin-madison-phone-numbers-api
artifact_total: 64
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://news.wisc.edu/feed/
- group: other
  href: https://artifacts.apis.io/university-of-wisconsin-madison/capabilities/university-of-wisconsin-madison-capability-edges.yml
  title: University of Wisconsin-Madison Business Capability Map
  type: CapabilityMap
  url: capabilities/university-of-wisconsin-madison-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.wisc.edu/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.wisc.edu/
- group: docs
  title: ''
  type: Documentation
  url: https://kb.wisc.edu/uw-apis/
- group: build
  title: ''
  type: SourceCode
  url: https://git.doit.wisc.edu/interop/external-docs/api-publisher-documentation
- group: auth
  href: https://artifacts.apis.io/university-of-wisconsin-madison/authentication/university-of-wisconsin-madison-authentication.yml
  title: ''
  type: Authentication
  url: authentication/university-of-wisconsin-madison-authentication.yml
- group: auth
  href: https://artifacts.apis.io/university-of-wisconsin-madison/scopes/university-of-wisconsin-madison-scopes.yml
  title: ''
  type: Scopes
  url: scopes/university-of-wisconsin-madison-scopes.yml
- group: design
  href: https://artifacts.apis.io/university-of-wisconsin-madison/errors/university-of-wisconsin-madison-errors.yml
  title: ''
  type: Errors
  url: errors/university-of-wisconsin-madison-errors.yml
- group: design
  href: https://artifacts.apis.io/university-of-wisconsin-madison/lifecycle/university-of-wisconsin-madison-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/university-of-wisconsin-madison-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/university-of-wisconsin-madison/conformance/university-of-wisconsin-madison-conformance.yml
  title: ''
  type: Conformance
  url: conformance/university-of-wisconsin-madison-conformance.yml
- group: design
  href: https://artifacts.apis.io/university-of-wisconsin-madison/rules/university-of-wisconsin-madison-rules.yml
  title: ''
  type: Rules
  url: rules/university-of-wisconsin-madison-rules.yml
- group: design
  href: https://artifacts.apis.io/university-of-wisconsin-madison/vocabulary/university-of-wisconsin-madison-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/university-of-wisconsin-madison-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/university-of-wisconsin-madison/json-ld/university-of-wisconsin-madison-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/university-of-wisconsin-madison-context.jsonld
- group: other
  title: ''
  type: IdentityFederation
  url: https://login.wisc.edu/idp/shibboleth
- group: learn
  title: ''
  type: CourseCatalog
  url: https://public.enroll.wisc.edu/search
- group: other
  title: ''
  type: ResearchRepository
  url: https://minds.wisc.edu/
- group: build
  title: ''
  type: LibraryCatalog
  url: https://search.library.wisc.edu/
- group: other
  title: ''
  type: ResearchComputing
  url: https://chtc.cs.wisc.edu/
- group: other
  title: ''
  type: OpenData
  url: https://data.wisc.edu/
- group: other
  title: ''
  type: AIPolicy
  url: https://it.wisc.edu/ai/generative-ai-uw-madison-use-policies/
- group: build
  title: ''
  type: AITooling
  url: https://it.wisc.edu/ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/UW-Madison-DoIT
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wisc.edu/privacy-notice/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://policy.wisc.edu/
- group: operate
  title: ''
  type: Status
  url: https://outages.doit.wisc.edu/
- group: operate
  title: ''
  type: Support
  url: https://kb.wisc.edu/
- group: company
  title: ''
  type: Blog
  url: https://news.wisc.edu/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/uw-madison/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/UWMadison
- group: auth
  href: https://artifacts.apis.io/university-of-wisconsin-madison/security/university-of-wisconsin-madison-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/university-of-wisconsin-madison-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-wisconsin-madison/plans/university-of-wisconsin-madison-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/university-of-wisconsin-madison-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/university-of-wisconsin-madison/rate-limits/university-of-wisconsin-madison-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/university-of-wisconsin-madison-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-wisconsin-madison/finops/university-of-wisconsin-madison-finops.yml
  title: ''
  type: FinOps
  url: finops/university-of-wisconsin-madison-finops.yml
- group: other
  href: https://artifacts.apis.io/university-of-wisconsin-madison/review.yml
  title: ''
  type: Review
  url: review.yml
- group: other
  href: https://artifacts.apis.io/university-of-wisconsin-madison/privacy/university-of-wisconsin-madison-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/university-of-wisconsin-madison-privacy-policy.yml
created: '2026-06-03'
description: 'The University of Wisconsin-Madison is a public land-grant research university in Madison, Wisconsin, and one of the very few institutions in this cohort that genuinely operates an API program of its own rather than pointing at a vendor''s. Its Division of Information Technology (DoIT) runs a formal API Program on a UW-owned Google Apigee organization (doit-ipt-apigee-prod-ce29), fronted by a public developer portal at developer.wisc.edu, and publishes eleven OpenAPI 3.0 contracts — 245 operations across Person, HR, Manifest (Grouper groups), Finance, Locations, Enterprise Billing and OAuth — every one of them served from api.wisc.edu or mock.api.wisc.edu with a wisc.edu contact. Nothing in this repository is a vendor contract running under the institution''s name: there is no Figshare, Pure, Ex Libris, Dataverse or Symplectic surface attributed here. Beyond the gateway, UW-Madison operates a fully public unauthenticated course-search API at public.enroll.wisc.edu, its own
  Shibboleth identity provider at login.wisc.edu speaking both SAML 2.0 and OpenID Connect, and a live OAI-PMH 2.0 endpoint for the MINDS@UW institutional repository. The honest limits: production access is gated behind a manual institutional approval per API product and is effectively closed to anyone without a UW NetID, the estate declares zero OAuth scopes, no contract carries a license or terms of service, and the developer portal is a client-rendered single-page app that returns an identical 2,138-byte shell for every URL — including ones that do not exist. Learning management runs on a Canvas tenant, recorded here as a tenant relationship and not as UW-Madison engineering.'
examples:
- key_count: 4
  name: University of Wisconsin-Madison Course Search Aggregate Example
  slug: university-of-wisconsin-madison-course-search-aggregate-example
- key_count: 3
  name: University of Wisconsin-Madison Course Search Search Example
  slug: university-of-wisconsin-madison-course-search-search-example
- key_count: 3
  name: University of Wisconsin-Madison Course Search Terms Example
  slug: university-of-wisconsin-madison-course-search-terms-example
finops:
- has_sources: true
  method: generated
  name: University of Wisconsin-Madison Finops
  primary_unit: ''
  service_category: Education
  slug: university-of-wisconsin-madison-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/university-of-wisconsin-madison.png
json_schemas:
- name: UW-Madison Public Course Search API data model
  property_count: 0
  slug: university-of-wisconsin-madison-course-search-api
- name: Enterprise Billing API data model
  property_count: 0
  slug: university-of-wisconsin-madison-enterprise-billing-api
- name: HR API data model
  property_count: 0
  slug: university-of-wisconsin-madison-hr-api
- name: Locations API data model
  property_count: 0
  slug: university-of-wisconsin-madison-locations-api
- name: Manifest API data model
  property_count: 0
  slug: university-of-wisconsin-madison-manifest-api
- name: Mock HR API data model
  property_count: 0
  slug: university-of-wisconsin-madison-mock-hr-api
- name: Mock Manifest API data model
  property_count: 0
  slug: university-of-wisconsin-madison-mock-manifest-api
- name: Mock Person API data model
  property_count: 0
  slug: university-of-wisconsin-madison-mock-person-api-certificates
- name: Mock Person API data model
  property_count: 0
  slug: university-of-wisconsin-madison-mock-person-api
- name: OAuth data model
  property_count: 0
  slug: university-of-wisconsin-madison-oauth-api
- name: Person API data model
  property_count: 0
  slug: university-of-wisconsin-madison-person-api
jsonld:
- class_count: 13
  name: University Of Wisconsin Madison Context
  property_count: 3
  slug: university-of-wisconsin-madison-context
layout: provider
modified: '2026-10-06'
name: University of Wisconsin-Madison
nav: Providers
network: true
overview: 'University of Wisconsin-Madison publishes 12 API contracts, indexed on the [APIs.io](https://apis.io/) network as 42 APIs, including Locations API, Academic Units API, Academic Appointments API, and 39 more. Tagged areas include University, Higher Education, Education, Public Research University, and United States.


  The University of Wisconsin-Madison catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  University of Wisconsin-Madison''s developer surface includes documentation, authentication, status page, support, engineering blog, and 31 more developer resources.'
plans:
- name: University of Wisconsin-Madison Plans Pricing
  plan_count: 2
  slug: university-of-wisconsin-madison-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 1
  name: University of Wisconsin-Madison Rate Limits
  slug: university-of-wisconsin-madison-rate-limits
rules:
- authorship: derived
  effective_rule_count: 10
  extends: []
  name: University of Wisconsin-Madison API Rules
  rule_count: 10
  severity_counts:
    error: 4
    hint: 0
    info: 1
    warn: 5
  slug: university-of-wisconsin-madison-rules
scopes:
- name: University of Wisconsin-Madison Scopes
  scope_count: 0
  slug: university-of-wisconsin-madison-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 43.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.88
      facet: regulatory
      mean: 18.4
      score: 37.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.06
  coverage:
    artifact_dirs: 27
    catalog_earned: 49.0
    catalog_earned_first_party: 0.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 31.8
    contract_quality: 65.0
    developer_ergonomics: 34.9
    discoverability: 53.6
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
  previous_composite: 43.1
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 7.9
      total: 38
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 37.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/university-of-wisconsin-madison/university-of-wisconsin-madison-2026-06-20T200421.png
security:
- kind: authentication
  name: University of Wisconsin-Madison Authentication
  slug: university-of-wisconsin-madison-authentication
  summary_line: oauth2 · 3 schemes
- kind: domain-security
  name: University of Wisconsin-Madison Domain Security
  slug: university-of-wisconsin-madison-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: university-of-wisconsin-madison
tags:
- University
- Higher Education
- Education
- Public Research University
- United States
- Wisconsin
- Big Ten
- Association of American Universities
- Identity
- Identity Federation
- Course Catalog
- Research Repository
- Student Information System
- Human Resources
- Finance
- Curriculum
website: https://www.wisc.edu/
---
