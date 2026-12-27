---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: false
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
  score: 21.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: University of Waterloo Agentic Access
  operation_count: 48
  slug: university-of-waterloo-agentic-access
  summary_line: 48 operations · 2 acting
api_count: 1
apis:
- baseURL: https://openapi.data.uwaterloo.ca/v3/
  baseurl_source: declared
  description: The AcademicOrganizations API from University of Waterloo — 2 operation(s) for academicorganizations.
  name: University of Waterloo AcademicOrganizations API
  phrasing_intents:
  - id: getV3AcademicOrganizations
    intent: List academic organizations
    question: What academic organizations are listed in the data?
  - id: getV3AcademicOrganizationsByOrganizationCode
    intent: Get an academic organization
    question: How do I look up one academic organization by its code?
  phrasing_ops: 2
  slug: university-of-waterloo-academicorganizations-api
- baseURL: https://openapi.data.uwaterloo.ca/v3/
  baseurl_source: declared
  description: The Account API from University of Waterloo — 5 operation(s) for account.
  name: University of Waterloo Account API
  phrasing_intents:
  - id: postV3AccountRegister
    intent: Request an API key
    question: How do I get an API key to start using the OpenData account?
  - id: getV3AccountByEmail
    intent: Check if an email has an API key
    question: Has my email already been registered for an API key?
  - id: getV3AccountByEmailNotify
    intent: Re-send the account confirmation email
    question: My confirmation email never arrived, can I get it sent again?
  - id: getV3AccountByEmailByApiKeyReset
    intent: Reset an account to pending confirmation
    question: How do I reset an account so it needs confirming again?
  - id: postV3AccountConfirm
    intent: Confirm an email and activate an account
    question: How do I activate my account once I have the confirmation code?
  phrasing_ops: 5
  slug: university-of-waterloo-account-api
- baseURL: https://openapi.data.uwaterloo.ca/v3/
  baseurl_source: declared
  description: The ClassSchedules API from University of Waterloo — 3 operation(s) for classschedules.
  name: University of Waterloo ClassSchedules API
  phrasing_intents:
  - id: getV3ClassSchedulesByTermCode
    intent: List course IDs with schedules in a term
    question: Which course IDs have classes scheduled in a given term?
  - id: getV3ClassSchedulesByTermCodeByCourseId
    intent: Get class schedules for a course
    question: What times and rooms are scheduled for a course in a term?
  - id: getV3ClassSchedulesByTermCodeBySubjectByCatalogNumber
    intent: Look up class meetings by subject and catalog number
    question: What times and rooms does a course like CS 135 have this term, if I only know its subject and catalog number?
  phrasing_ops: 3
  slug: university-of-waterloo-classschedules-api
- baseURL: https://openapi.data.uwaterloo.ca/v3/
  baseurl_source: declared
  description: The Courses API from University of Waterloo — 5 operation(s) for courses.
  name: University of Waterloo Courses API
  phrasing_intents:
  - id: getV3CoursesByTermCode
    intent: List courses offered in a term
    question: Which courses are offered in a given term?
  - id: getV3CoursesByTermCodeByCourseId
    intent: Get one course in a term
    question: What are the details of a single course in a term?
  - id: getV3CoursesByTermCodeByCourseIdByOfferNumber
    intent: Get one course offer
    question: What are the details of a specific course offer?
  - id: getV3CoursesByTermCodeBySubject
    intent: Get courses offered in a term and subject
    question: What courses are offered in a given term for one subject?
  - id: getV3CoursesByTermCodeBySubjectByCatalogNumber
    intent: Look up a course by catalog number
    question: What are the details of a single course, such as CS 111?
  phrasing_ops: 5
  slug: university-of-waterloo-courses-api
- baseURL: https://openapi.data.uwaterloo.ca/v3/
  baseurl_source: declared
  description: The ExamSchedules API from University of Waterloo — 2 operation(s) for examschedules.
  name: University of Waterloo ExamSchedules API
  phrasing_intents:
  - id: getV3ExamSchedules
    intent: Get exam schedules for the current term
    question: When are final exams scheduled for the current term?
  - id: getV3ExamSchedulesByCode
    intent: Get exam schedules for a term
    question: What exam schedule is published for a specific term?
  phrasing_ops: 2
  slug: university-of-waterloo-examschedules-api
- baseURL: https://openapi.data.uwaterloo.ca/v3/
  baseurl_source: declared
  description: The FoodServices API from University of Waterloo — 6 operation(s) for foodservices.
  name: University of Waterloo FoodServices API
  phrasing_intents:
  - id: getV3FoodServicesOutlets
    intent: List food service locations
    question: Which food services are available on campus?
  - id: getV3FoodServicesOutletsById
    intent: Get a food service location by ID
    question: How do I look up a food service location by its ID?
  - id: getV3FoodServicesOutletsByName
    intent: Get a food services outlet
    question: Which food services locations are in the cafeteria and student housing?
  - id: getV3FoodServicesFranchises
    intent: List food service franchises
    question: Which food franchises operate on campus?
  - id: getV3FoodServicesFranchisesById
    intent: Get a food service franchise by ID
    question: How do I look up a food franchise by its ID?
  - id: getV3FoodServicesFranchisesByName
    intent: Get a food services franchise
    question: Which restaurant franchise, like Tim Hortons or Subways, is on campus?
  phrasing_ops: 6
  slug: university-of-waterloo-foodservices-api
- baseURL: https://openapi.data.uwaterloo.ca/v3/
  baseurl_source: declared
  description: The HolidayDates API from University of Waterloo — 3 operation(s) for holidaydates.
  name: University of Waterloo HolidayDates API
  phrasing_intents:
  - id: getV3HolidayDatesPaidholidays
    intent: List all paid holidays
    question: Which paid holidays does the university observe?
  - id: getV3HolidayDatesPaidholidaysByYear
    intent: Get paid holidays for a year
    question: What paid holidays fall in a given year?
  - id: getV3HolidayDatesPaidholidaysIcs
    intent: Download paid holidays as an ICS file
    question: Can I download the paid holidays as an ICS calendar file?
  phrasing_ops: 3
  slug: university-of-waterloo-holidaydates-api
- baseURL: https://openapi.data.uwaterloo.ca/v3/
  baseurl_source: declared
  description: The ImportantDates API from University of Waterloo — 2 operation(s) for importantdates.
  name: University of Waterloo ImportantDates API
  phrasing_intents:
  - id: getV3ImportantDates
    intent: List important academic dates
    question: What are the important dates for the current academic year?
  - id: getV3ImportantDatesByYear
    intent: Get important dates for an academic year
    question: What are the important dates for a specific academic year?
  phrasing_ops: 2
  slug: university-of-waterloo-importantdates-api
- baseURL: https://openapi.data.uwaterloo.ca/v3/
  baseurl_source: declared
  description: The Locations API from University of Waterloo — 6 operation(s) for locations.
  name: University of Waterloo Locations API
  phrasing_intents:
  - id: getV3Locations
    intent: List all campus buildings
    question: What are the locations of all buildings on campus?
  - id: getV3LocationsGeojson
    intent: Export all campus buildings as GeoJSON
    question: Can I download all campus buildings as GeoJSON for a map?
  - id: getV3LocationsByLocationCode
    intent: Look up a building by code
    question: What is the location of a building given its code?
  - id: getV3LocationsByLocationCodeGeojson
    intent: Export one building as GeoJSON
    question: Can I get a single building's location as GeoJSON?
  - id: getV3LocationsSearchByLocationName
    intent: Search buildings by name
    question: Which buildings have a name containing a word?
  - id: getV3LocationsSearchByLocationNameGeojson
    intent: Export matching buildings as GeoJSON
    question: Can I get all buildings matching a name as GeoJSON?
  phrasing_ops: 6
  slug: university-of-waterloo-locations-api
- baseURL: https://openapi.data.uwaterloo.ca/v3/
  baseurl_source: declared
  description: The Subjects API from University of Waterloo — 3 operation(s) for subjects.
  name: University of Waterloo Subjects API
  phrasing_intents:
  - id: getV3Subjects
    intent: List all subject codes and names
    question: What subject codes and names are available?
  - id: getV3SubjectsByCode
    intent: Look up one subject by code
    question: What does a particular subject code stand for?
  - id: getV3SubjectsAssociatedtoByOrganizationCode
    intent: List subjects taught by an organization
    question: Which subjects does a given academic organization teach?
  phrasing_ops: 3
  slug: university-of-waterloo-subjects-api
- baseURL: https://openapi.data.uwaterloo.ca/v3/
  baseurl_source: declared
  description: The Terms API from University of Waterloo — 3 operation(s) for terms.
  name: University of Waterloo Terms API
  phrasing_intents:
  - id: getV3Terms
    intent: List all terms effective now
    question: Which academic terms are currently effective?
  - id: getV3TermsCurrent
    intent: Get the current term
    question: Which term is the current one?
  - id: getV3TermsByCode
    intent: Get a term by its code
    question: What does a particular term code mean?
  phrasing_ops: 3
  slug: university-of-waterloo-terms-api
- baseURL: https://openapi.data.uwaterloo.ca/v3/
  baseurl_source: declared
  description: The Wcms API from University of Waterloo — 8 operation(s) for wcms.
  name: University of Waterloo Wcms API
  phrasing_intents:
  - id: getV3Wcms
    intent: List active WCMS sites
    question: Which websites are published on the university's WCMS?
  - id: getV3WcmsById
    intent: Get a WCMS site by ID
    question: How do I look up one WCMS site by its site ID?
  - id: getV3WcmsLatestnewsByMaxItems
    intent: Get the latest news across all sites
    question: What's the newest news across all university websites?
  - id: getV3WcmsLatesteventsByMaxItems
    intent: Get the latest events across all sites
    question: What events are coming up across the university?
  - id: getV3WcmsLatestpostsByMaxItems
    intent: Get the latest blog posts across all sites
    question: What blog posts have been published across the university?
  - id: getV3WcmsByIdNews
    intent: List news items for a site
    question: How do I get the news published on one university website?
  - id: getV3WcmsByIdPosts
    intent: List blog posts for a site
    question: What blog posts has one university website published?
  - id: getV3WcmsByIdEvents
    intent: List events for a site
    question: How do I get the events published on one university website?
  phrasing_ops: 8
  slug: university-of-waterloo-wcms-api
- description: A second, deliberately gated University of Waterloo API programme providing authenticated access to data from authoritative source systems including Quest (student information) and WatIAM (identity an
  name: University of Waterloo SourceAPI
  slug: university-of-waterloo-sourceapi
- description: The REST backend of UWSpace, the University of Waterloo institutional repository, running DSpace 8.4 on a University of Waterloo Libraries host. The root document at /server/api returns a HAL index of
  name: UWSpace DSpace REST API
  slug: uwspace-dspace-rest-api
- description: The OAI-PMH 2.0 metadata harvesting endpoint for UWSpace, the University of Waterloo institutional repository. A verb=Identify request returns protocolVersion 2.0, repositoryName UWSpace, an adminEmai
  name: UWSpace OAI-PMH Endpoint
  slug: uwspace-oai-pmh
- description: The University of Waterloo's own SAML 2.0 identity provider metadata, served as XML from idp.uwaterloo.ca. The EntityDescriptor carries entityID https://idp.uwaterloo.ca/idp/shibboleth, a shibboleth S
  name: University of Waterloo Shibboleth Identity Provider
  slug: university-of-waterloo-shibboleth-idp
- description: Waterloo's named research-data collection on Borealis, the Canadian consortial Dataverse repository operated by Scholars Portal for the Ontario Council of University Libraries. The collection is Water
  name: University of Waterloo Dataverse Collection (Borealis)
  slug: university-of-waterloo-borealis-collection
- description: The University of Waterloo is Crossref member 6095, holding DOI prefix 10.15353 with 3,104 DOIs registered as of 2026-09-01. This is an identifier-registry membership — a fact about Waterloo, shared w
  name: University of Waterloo Crossref Membership
  slug: university-of-waterloo-crossref-member
- description: The University of Waterloo's Research Organization Registry record, ROR ID https://ror.org/01aff2v68, carrying the uwaterloo.ca domain, an establishment year of 1956, and cross-references to Funder Re
  name: University of Waterloo ROR Record
  slug: university-of-waterloo-ror-record
- description: Waterloo's public service status page at status.uwaterloo.ca, with the full Statuspage v2 JSON API behind it — status.json, summary.json and an RSS incident history all return 200 unauthenticated. The
  name: University of Waterloo Status API
  slug: university-of-waterloo-status-api
artifact_total: 71
collections:
- collection_type: open
  name: Waterloo OpenData AcademicOrganizations API
  slug: open-university-of-waterloo-academicorganizations-api
- collection_type: open
  name: Waterloo OpenData AcademicOrganizations Account API
  slug: open-university-of-waterloo-account-api
- collection_type: open
  name: Waterloo OpenData AcademicOrganizations ClassSchedules API
  slug: open-university-of-waterloo-classschedules-api
- collection_type: open
  name: Waterloo OpenData AcademicOrganizations Courses API
  slug: open-university-of-waterloo-courses-api
- collection_type: open
  name: Waterloo OpenData AcademicOrganizations ExamSchedules API
  slug: open-university-of-waterloo-examschedules-api
- collection_type: open
  name: Waterloo OpenData AcademicOrganizations FoodServices API
  slug: open-university-of-waterloo-foodservices-api
- collection_type: open
  name: Waterloo OpenData AcademicOrganizations HolidayDates API
  slug: open-university-of-waterloo-holidaydates-api
- collection_type: open
  name: Waterloo OpenData AcademicOrganizations ImportantDates API
  slug: open-university-of-waterloo-importantdates-api
- collection_type: open
  name: Waterloo OpenData AcademicOrganizations Locations API
  slug: open-university-of-waterloo-locations-api
- collection_type: open
  name: Waterloo OpenData AcademicOrganizations Subjects API
  slug: open-university-of-waterloo-subjects-api
- collection_type: open
  name: Waterloo OpenData AcademicOrganizations Terms API
  slug: open-university-of-waterloo-terms-api
- collection_type: open
  name: Waterloo OpenData AcademicOrganizations Wcms API
  slug: open-university-of-waterloo-wcms-api
common:
- group: operate
  title: ''
  type: Deprecation
  url: https://uwaterloo.atlassian.net/wiki/spaces/UWAPI/blog/2020/09/17/34163165086
- group: agent
  href: https://artifacts.apis.io/university-of-waterloo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/university-of-waterloo/changelog/university-of-waterloo-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/university-of-waterloo-changelog.yml
- group: design
  href: https://artifacts.apis.io/university-of-waterloo/conventions/university-of-waterloo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/university-of-waterloo-conventions.yml
- group: other
  href: https://artifacts.apis.io/university-of-waterloo/overlays/university-of-waterloo-academicorganizations-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/university-of-waterloo-academicorganizations-api-overlay.yaml
- group: design
  href: https://artifacts.apis.io/university-of-waterloo/rules/university-of-waterloo-rules.yml
  title: ''
  type: Spectral
  url: rules/university-of-waterloo-rules.yml
- group: design
  href: https://artifacts.apis.io/university-of-waterloo/rules/university-of-waterloo-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/university-of-waterloo-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/university-of-waterloo/data-model/university-of-waterloo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/university-of-waterloo-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://soc.uwaterloo.ca
- group: auth
  href: https://artifacts.apis.io/university-of-waterloo/well-known/university-of-waterloo-uwaterloo-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/university-of-waterloo-uwaterloo-security.txt
- group: auth
  href: https://artifacts.apis.io/university-of-waterloo/well-known/university-of-waterloo-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/university-of-waterloo-status-security.txt
- group: auth
  href: https://artifacts.apis.io/university-of-waterloo/well-known/university-of-waterloo-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/university-of-waterloo-security.txt
- group: other
  href: https://artifacts.apis.io/university-of-waterloo/hosts/university-of-waterloo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/university-of-waterloo-hosts.yml
- group: build
  href: https://artifacts.apis.io/university-of-waterloo/integrations/university-of-waterloo-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/university-of-waterloo-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/university-of-waterloo/vendors/university-of-waterloo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/university-of-waterloo-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://uwaterloo.ca/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://uwaterloo.ca/api/
- group: docs
  title: ''
  type: Documentation
  url: https://uwaterloo.atlassian.net/wiki/spaces/UWAPI/overview
- group: docs
  title: ''
  type: APIReference
  url: https://openapi.data.uwaterloo.ca/swagger/v1/swagger.json
- group: docs
  title: ''
  type: Swagger
  url: https://openapi.data.uwaterloo.ca/api-docs/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://uwaterloo.atlassian.net/wiki/spaces/UWAPI/pages/34025641600/Getting+Started+-+OpenAPI
- group: start
  title: ''
  type: SignUp
  url: https://uwaterloo.atlassian.net/wiki/spaces/UWAPI/pages/34025641600/Getting+Started+-+OpenAPI
- group: commercial
  title: ''
  type: TermsOfService
  url: https://uwaterloo.atlassian.net/wiki/spaces/UWAPI/pages/34019780998/Terms+of+Service+SourceAPI
- group: other
  title: ''
  type: AcceptableUsePolicy
  url: https://uwaterloo.atlassian.net/wiki/spaces/UWAPI/pages/34019781061/Acceptable+Use+Policy+SourceAPI
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://uwaterloo.ca/privacy/
- group: auth
  title: ''
  type: Compliance
  url: https://uwaterloo.ca/secretariat-general-counsel/policies-procedures-guidelines/policy-46-information-management
- group: operate
  title: ''
  type: StatusPage
  url: https://status.uwaterloo.ca/
- group: operate
  title: ''
  type: ChangeLog
  url: https://uwaterloo.atlassian.net/wiki/spaces/UWAPI/blog/2026/01/23/44869681282/Open+Data+API+Functional+Changes
- group: operate
  title: ''
  type: Roadmap
  url: https://uwaterloo.atlassian.net/wiki/spaces/UWAPI/pages/34019779689/Roadmap+-+OpenAPI
- group: operate
  title: ''
  type: Support
  url: https://uwaterloo.atlassian.net/servicedesk/customer/portal/115
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/uWaterloo/Datasets/issues
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/uWaterloo
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/uWaterloo/Datasets
- group: agent
  title: ''
  type: WellKnown
  url: https://uwaterloo.ca/.well-known/security.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/university-of-waterloo/
- group: company
  title: ''
  type: Blog
  url: https://uwaterloo.ca/news/
- group: other
  title: ''
  type: OpenData
  url: https://uwaterloo.atlassian.net/wiki/spaces/UWAPI/pages/34019779691/Datasets+OpenAPI
- group: learn
  title: ''
  type: CourseCatalog
  url: https://uwaterloo.atlassian.net/wiki/spaces/UWAPI/pages/34006663321/Course+Schedule
- group: other
  title: ''
  type: ResearchRepository
  url: https://uwspace.uwaterloo.ca/
- group: other
  title: ''
  type: IdentityFederation
  url: https://idp.uwaterloo.ca/idp/shibboleth
- group: other
  title: ''
  type: AIPolicy
  url: https://uwaterloo.ca/artificial-intelligence-institute/
- group: design
  href: https://artifacts.apis.io/university-of-waterloo/conformance/university-of-waterloo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/university-of-waterloo-conformance.yml
- group: design
  href: https://artifacts.apis.io/university-of-waterloo/lifecycle/university-of-waterloo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/university-of-waterloo-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/university-of-waterloo/capabilities/university-of-waterloo-capability-edges.yml
  title: University of Waterloo Business Capability Map
  type: CapabilityMap
  url: capabilities/university-of-waterloo-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/university-of-waterloo/agentic-access/university-of-waterloo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/university-of-waterloo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/university-of-waterloo/security/university-of-waterloo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/university-of-waterloo-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/university-of-waterloo/security/university-of-waterloo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/university-of-waterloo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/university-of-waterloo/authentication/university-of-waterloo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/university-of-waterloo-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-waterloo/plans/university-of-waterloo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/university-of-waterloo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/university-of-waterloo/rate-limits/university-of-waterloo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/university-of-waterloo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-waterloo/finops/university-of-waterloo-finops.yml
  title: ''
  type: FinOps
  url: finops/university-of-waterloo-finops.yml
- group: other
  href: https://artifacts.apis.io/university-of-waterloo/review.yml
  title: ''
  type: Review
  url: review.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-waterloo/terms/university-of-waterloo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/university-of-waterloo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/university-of-waterloo/privacy/university-of-waterloo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/university-of-waterloo-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/university-of-waterloo/deprecation/university-of-waterloo-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/university-of-waterloo-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/university-of-waterloo/eligibility/university-of-waterloo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/university-of-waterloo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/university-of-waterloo/ai-preferences/university-of-waterloo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/university-of-waterloo-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-waterloo/data-license/university-of-waterloo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/university-of-waterloo-data-license.yml
created: '2026-06-03'
description: 'The University of Waterloo is a public research university in Waterloo, Ontario, Canada, known for cooperative education and for strength in mathematics, engineering and computer science. Unusually for this cohort, Waterloo genuinely operates its own API programme rather than appearing programmable through a vendor''s contract: the Open Data API v3 at openapi.data.uwaterloo.ca is Waterloo-built and Waterloo-hosted, publishes a first-party OpenAPI at /swagger/v1/swagger.json, exposes 48 self-serve key-authenticated operations across courses, class and exam schedules, terms, subjects, academic organizations, locations, food services, important dates and web content, and carries a dated release-note stream, a published 120 requests-per-minute cap and a completed v2 retirement. Alongside it Waterloo runs a second, deliberately gated SourceAPI over authoritative Quest and WatIAM data, its own Shibboleth identity provider at idp.uwaterloo.ca, and the UWSpace institutional repository
  with DSpace REST and OAI-PMH endpoints on a Waterloo Libraries host. What it does not run is the research-data platform: Waterloo''s data collection is a tenancy on the consortial Borealis Dataverse, and its status page is a Statuspage tenancy — both recorded here as relationships, not as Waterloo engineering. There is no unified developer portal spanning the three programmes; documentation is split between a Confluence space, a GitHub wiki and a Swagger UI.'
examples:
- key_count: 5
  name: University of Waterloo Academicorganization Detail Example
  slug: university-of-waterloo-academicorganization-detail-example
- key_count: 19
  name: University of Waterloo Course Detail Example
  slug: university-of-waterloo-course-detail-example
- key_count: 7
  name: University of Waterloo Location Detail Example
  slug: university-of-waterloo-location-detail-example
- key_count: 7
  name: University of Waterloo Term Current Example
  slug: university-of-waterloo-term-current-example
finops:
- has_sources: true
  method: generated
  name: University of Waterloo Finops
  primary_unit: ''
  service_category: Education
  slug: university-of-waterloo-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/university-of-waterloo.png
json_schemas:
- name: AcademicOrganization
  property_count: 5
  slug: university-of-waterloo-academic-organization
- name: AcademicOrganization
  property_count: 5
  slug: university-of-waterloo-academicorganization
- name: Class
  property_count: 16
  slug: university-of-waterloo-class
- name: Course
  property_count: 19
  slug: university-of-waterloo-course
- name: Exam
  property_count: 10
  slug: university-of-waterloo-exam
- name: FoodServicesFranchise
  property_count: 7
  slug: university-of-waterloo-food-services-franchise
- name: FoodServicesFranchises
  property_count: 3
  slug: university-of-waterloo-food-services-franchises
- name: FoodServicesOutlet
  property_count: 21
  slug: university-of-waterloo-food-services-outlet
- name: FoodServicesOutlets
  property_count: 3
  slug: university-of-waterloo-food-services-outlets
- name: ImportantDate
  property_count: 10
  slug: university-of-waterloo-important-date
- name: LocationGeo
  property_count: 2
  slug: university-of-waterloo-location-geo
- name: Location
  property_count: 7
  slug: university-of-waterloo-location
- name: PaidHoliday
  property_count: 2
  slug: university-of-waterloo-paid-holiday
- name: SiteBlogPost
  property_count: 11
  slug: university-of-waterloo-site-blog-post
- name: SiteEvent
  property_count: 18
  slug: university-of-waterloo-site-event
- name: SiteNews
  property_count: 8
  slug: university-of-waterloo-site-news
- name: Site
  property_count: 9
  slug: university-of-waterloo-site
- name: Subject
  property_count: 5
  slug: university-of-waterloo-subject
- name: Term
  property_count: 7
  slug: university-of-waterloo-term
json_structures:
- name: University of Waterloo Course Structure
  property_count: 11
  slug: university-of-waterloo-course-structure
- name: University of Waterloo Location Structure
  property_count: 6
  slug: university-of-waterloo-location-structure
- name: University of Waterloo Subject Structure
  property_count: 5
  slug: university-of-waterloo-subject-structure
- name: University of Waterloo Term Structure
  property_count: 7
  slug: university-of-waterloo-term-structure
jsonld:
- class_count: 28
  name: University Of Waterloo Context
  property_count: 0
  slug: university-of-waterloo-context
layout: provider
modified: '2026-09-01'
name: University of Waterloo
nav: Providers
network: true
overview: 'University of Waterloo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including AcademicOrganizations API, Account API, ClassSchedules API, and 17 more. Tagged areas include Education, Higher Education, University, Open Data, and Canada.


  The University of Waterloo catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  University of Waterloo''s developer surface includes changelog, documentation, API reference, getting-started guide, signup flow, support, engineering blog, and 51 more developer resources.'
plans:
- name: University of Waterloo Plans Pricing
  plan_count: 2
  slug: university-of-waterloo-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 3
  name: University of Waterloo Rate Limits
  slug: university-of-waterloo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: University of Waterloo — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: university-of-waterloo-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 5
  extends: []
  name: University of Waterloo API Rules
  rule_count: 5
  severity_counts:
    error: 2
    hint: 1
    info: 0
    warn: 2
  slug: university-of-waterloo-rules
score:
  band: strong
  composite: 63.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.58
      facet: regulatory
      mean: 18.4
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.63
  coverage:
    artifact_dirs: 46
    catalog_earned: 72.5
    catalog_earned_first_party: 12.0
    catalog_gap: 42.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 31.8
    contract_quality: 66.6
    developer_ergonomics: 57.6
    discoverability: 76.8
    operational_transparency: 88.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 63.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/university-of-waterloo/university-of-waterloo-2026-06-20T200326.png
security:
- kind: authentication
  name: University of Waterloo Authentication
  slug: university-of-waterloo-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: University of Waterloo Domain Security
  slug: university-of-waterloo-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: University of Waterloo Vulnerability Disclosure
  slug: university-of-waterloo-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: find-campus-location
  slug: university-of-waterloo-find-campus-location
  url: https://artifacts.apis.io/university-of-waterloo/skills/university-of-waterloo-find-campus-location.md
- name: lookup-course-offerings
  slug: university-of-waterloo-lookup-course-offerings
  url: https://artifacts.apis.io/university-of-waterloo/skills/university-of-waterloo-lookup-course-offerings.md
slug: university-of-waterloo
tags:
- Education
- Higher Education
- University
- Open Data
- Canada
- Ontario
- Research
- Research Data
- Course Catalog
- Identity Federation
- Research Repository
- Campus Life
website: https://uwaterloo.ca/
---
