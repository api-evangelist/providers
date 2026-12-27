---
access_model:
  confidence: high
  label: No public onboarding · bearer token issued against a PoliTO institutional account
  onboarding: unknown
  pricing: free
  public: false
  source:
  - authentication
  - openapi
  - probe
  trial: false
  try_now: false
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 30
  human_in_the_loop: 0
  name: Politecnico di Torino Agentic Access
  operation_count: 91
  slug: politecnico-di-torino-agentic-access
  summary_line: 91 operations · 30 acting
api_count: 3
apis:
- description: Politecnico di Torino's official React Native mobile applications for students and faculty, open-sourced under EUPL-1.2 in the verified @polito GitHub organisation. They are the reference consumers of
  name: PoliTO Students App (mobile backend client)
  slug: students-app
- description: Institutional open-data portal publishing freely reusable academic datasets — study programmes and courses, student enrolment, international students, graduates, mobility and doctoral programmes — und
  name: PoliTO Open Data
  slug: open-data
- description: Machine-readable SAML 2.0 identity-provider metadata for Politecnico di Torino, served from the university's own address space at idp.polito.it (130.192.55.75) and mirrored at idem.polito.it. Verified
  name: Politecnico di Torino Shibboleth Identity Provider (IDEM GARR / eduGAIN)
  slug: identity-federation
- description: OAI-PMH 2.0 harvesting service over IRIS, Politecnico di Torino's institutional research repository, reachable at https://iris.polito.it/oai/request. Verified live on 2026-08-30 across Identify, ListM
  name: IRIS PoliTO OAI-PMH Metadata Service (CINECA deployment)
  slug: iris-oai
- baseURL: https://app.didattica.polito.it/api
  baseurl_source: declared
  description: Announcements resources of the Polito Faculty API, split per tag from openapi/_original/. Operated by Politecnico di Torino on app.didattica.polito.it; the contract is authored by the university in Ty
  name: Politecnico di Torino Announcements API
  slug: politecnico-di-torino-announcements-api
- baseURL: https://app.didattica.polito.it/api
  baseurl_source: declared
  description: Auth resources of the Polito Faculty API, split per tag from openapi/_original/. Operated by Politecnico di Torino on app.didattica.polito.it; the contract is authored by the university in TypeSpec an
  name: Politecnico di Torino Auth API
  slug: politecnico-di-torino-auth-api
- baseURL: https://app.didattica.polito.it/api
  baseurl_source: declared
  description: Bookings resources of the Polito Faculty API, split per tag from openapi/_original/. Operated by Politecnico di Torino on app.didattica.polito.it; the contract is authored by the university in TypeSpe
  name: Politecnico di Torino Bookings API
  slug: politecnico-di-torino-bookings-api
- baseURL: https://app.didattica.polito.it/api
  baseurl_source: declared
  description: Courses resources of the Polito Faculty API, split per tag from openapi/_original/. Operated by Politecnico di Torino on app.didattica.polito.it; the contract is authored by the university in TypeSpec
  name: Politecnico di Torino Courses API
  slug: politecnico-di-torino-courses-api
- baseURL: https://app.didattica.polito.it/api
  baseurl_source: declared
  description: Esc resources of the Polito Students API, split per tag from openapi/_original/. Operated by Politecnico di Torino on app.didattica.polito.it; the contract is authored by the university in TypeSpec an
  name: Politecnico di Torino Esc API
  slug: politecnico-di-torino-esc-api
- baseURL: https://app.didattica.polito.it/api
  baseurl_source: declared
  description: 'Exams resources of the Polito Students API, split per tag from openapi/_original/. Operated by Politecnico di Torino on app.didattica.polito.it; the contract is authored by the university in TypeSpec '
  name: Politecnico di Torino Exams API
  slug: politecnico-di-torino-exams-api
- baseURL: https://app.didattica.polito.it/api
  baseurl_source: declared
  description: Job Offers resources of the Polito Students API, split per tag from openapi/_original/. Operated by Politecnico di Torino on app.didattica.polito.it; the contract is authored by the university in Type
  name: Politecnico di Torino Job offers API
  slug: politecnico-di-torino-job-offers-api
- baseURL: https://app.didattica.polito.it/api
  baseurl_source: declared
  description: Lectures resources of the Polito Faculty API, split per tag from openapi/_original/. Operated by Politecnico di Torino on app.didattica.polito.it; the contract is authored by the university in TypeSpe
  name: Politecnico di Torino Lectures API
  slug: politecnico-di-torino-lectures-api
- baseURL: https://app.didattica.polito.it/api
  baseurl_source: declared
  description: News resources of the Polito Faculty API, split per tag from openapi/_original/. Operated by Politecnico di Torino on app.didattica.polito.it; the contract is authored by the university in TypeSpec an
  name: Politecnico di Torino News API
  slug: politecnico-di-torino-news-api
- baseURL: https://app.didattica.polito.it/api
  baseurl_source: declared
  description: Offering resources of the Polito Students API, split per tag from openapi/_original/. Operated by Politecnico di Torino on app.didattica.polito.it; the contract is authored by the university in TypeSp
  name: Politecnico di Torino Offering API
  slug: politecnico-di-torino-offering-api
- baseURL: https://app.didattica.polito.it/api
  baseurl_source: declared
  description: 'People resources of the Polito Faculty API, split per tag from openapi/_original/. Operated by Politecnico di Torino on app.didattica.polito.it; the contract is authored by the university in TypeSpec '
  name: Politecnico di Torino People API
  slug: politecnico-di-torino-people-api
- baseURL: https://app.didattica.polito.it/api
  baseurl_source: declared
  conformant_ops: 2
  description: 'Places resources of the Polito Faculty API, split per tag from openapi/_original/. Operated by Politecnico di Torino on app.didattica.polito.it; the contract is authored by the university in TypeSpec '
  name: Politecnico di Torino Places API
  slug: politecnico-di-torino-places-api
- baseURL: https://app.didattica.polito.it/api
  baseurl_source: declared
  description: Student resources of the Polito Students API, split per tag from openapi/_original/. Operated by Politecnico di Torino on app.didattica.polito.it; the contract is authored by the university in TypeSpe
  name: Politecnico di Torino Student API
  slug: politecnico-di-torino-student-api
- baseURL: https://app.didattica.polito.it/api
  baseurl_source: declared
  description: Surveys resources of the Polito Students API, split per tag from openapi/_original/. Operated by Politecnico di Torino on app.didattica.polito.it; the contract is authored by the university in TypeSpe
  name: Politecnico di Torino Surveys API
  slug: politecnico-di-torino-surveys-api
- baseURL: https://app.didattica.polito.it/api
  baseurl_source: declared
  description: Tickets resources of the Polito Students API, split per tag from openapi/_original/. Operated by Politecnico di Torino on app.didattica.polito.it; the contract is authored by the university in TypeSpe
  name: Politecnico di Torino Tickets API
  slug: politecnico-di-torino-tickets-api
- baseURL: https://idp.polito.it/idp/shibboleth
  baseurl_source: declared
  description: Campus building and room lookup.
  name: Politecnico di Torino Campus API
  slug: politecnico-di-torino-campus-api
- baseURL: https://idp.polito.it/idp/shibboleth
  baseurl_source: declared
  description: People, department and teaching lookup behind the polito.it site search.
  name: Politecnico di Torino Directory API
  slug: politecnico-di-torino-directory-api
- baseURL: https://app.didattica.polito.it/api
  baseurl_source: declared
  description: The Emergencies API from Politecnico di Torino, for emergencies.
  name: Politecnico di Torino Emergencies API
  slug: politecnico-di-torino-emergencies-api
- baseURL: https://app.didattica.polito.it/api
  baseurl_source: declared
  description: The Event Admissions API from Politecnico di Torino, for event admissions.
  name: Politecnico di Torino Event Admissions API
  slug: politecnico-di-torino-event-admissions-api
artifact_total: 113
collections:
- collection_type: open
  name: Polito Faculty API — Announcements
  slug: open-politecnico-di-torino-announcements-api
- collection_type: open
  name: Polito Faculty API — Auth
  slug: open-politecnico-di-torino-auth-api
- collection_type: open
  name: Polito Faculty API — Bookings
  slug: open-politecnico-di-torino-bookings-api
- collection_type: open
  name: Polito Faculty API — Courses
  slug: open-politecnico-di-torino-courses-api
- collection_type: open
  name: Polito Students API — Esc
  slug: open-politecnico-di-torino-esc-api
- collection_type: open
  name: Polito Students API — Exams
  slug: open-politecnico-di-torino-exams-api
- collection_type: open
  name: Polito Students API — Job offers
  slug: open-politecnico-di-torino-job-offers-api
- collection_type: open
  name: Polito Faculty API — Lectures
  slug: open-politecnico-di-torino-lectures-api
- collection_type: open
  name: Polito Faculty API — News
  slug: open-politecnico-di-torino-news-api
- collection_type: open
  name: Polito Students API — Offering
  slug: open-politecnico-di-torino-offering-api
- collection_type: open
  name: Polito Faculty API — People
  slug: open-politecnico-di-torino-people-api
- collection_type: open
  name: Polito Faculty API — Places
  slug: open-politecnico-di-torino-places-api
- collection_type: open
  name: Polito Students API — Student
  slug: open-politecnico-di-torino-student-api
- collection_type: open
  name: Polito Students API — Surveys
  slug: open-politecnico-di-torino-surveys-api
- collection_type: open
  name: Polito Students API — Tickets
  slug: open-politecnico-di-torino-tickets-api
common:
- group: design
  href: https://artifacts.apis.io/politecnico-di-torino/rules/politecnico-di-torino-rules.yml
  title: ''
  type: Spectral
  url: rules/politecnico-di-torino-rules.yml
- group: design
  href: https://artifacts.apis.io/politecnico-di-torino/rules/politecnico-di-torino-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/politecnico-di-torino-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/politecnico-di-torino/json-ld/politecnico-di-torino-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/politecnico-di-torino-context.jsonld
- group: design
  href: https://artifacts.apis.io/politecnico-di-torino/vocabulary/politecnico-di-torino-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/politecnico-di-torino-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/politecnico-di-torino/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/politecnico-di-torino/data-model/politecnico-di-torino-data-model.yml
  title: ''
  type: DataModel
  url: data-model/politecnico-di-torino-data-model.yml
- group: design
  href: https://artifacts.apis.io/politecnico-di-torino/errors/politecnico-di-torino-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/politecnico-di-torino-problem-types.yml
- group: design
  href: https://artifacts.apis.io/politecnico-di-torino/conformance/politecnico-di-torino-conformance.yml
  title: ''
  type: Conformance
  url: conformance/politecnico-di-torino-conformance.yml
- group: other
  href: https://artifacts.apis.io/politecnico-di-torino/overlays/politecnico-di-torino-places-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/politecnico-di-torino-places-api-certification-overlay.yaml
- group: other
  href: https://artifacts.apis.io/politecnico-di-torino/hosts/politecnico-di-torino-hosts.yml
  title: ''
  type: Hosts
  url: hosts/politecnico-di-torino-hosts.yml
- group: build
  href: https://artifacts.apis.io/politecnico-di-torino/integrations/politecnico-di-torino-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/politecnico-di-torino-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/politecnico-di-torino/vendors/politecnico-di-torino-vendors.yml
  title: ''
  type: Vendors
  url: vendors/politecnico-di-torino-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.polito.it/en/polito/communication-and-press-office/news
- group: company
  title: ''
  type: BlogRSS
  url: https://www.polito.it/rss.xml
- group: other
  href: https://artifacts.apis.io/politecnico-di-torino/capabilities/politecnico-di-torino-capability-edges.yml
  title: Politecnico di Torino Business Capability Map
  type: CapabilityMap
  url: capabilities/politecnico-di-torino-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/polito/rn-apps/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/polito/rn-apps/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/polito/rn-apps/blob/main/SECURITY.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/polito/rn-apps/blob/main/CONTRIBUTING.md
- group: commercial
  title: EUPL-1.2
  type: License
  url: https://github.com/polito/rn-apps/blob/main/LICENSE.md
- group: agent
  href: https://artifacts.apis.io/politecnico-di-torino/agentic-access/politecnico-di-torino-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/politecnico-di-torino-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/politecnico-di-torino/security/politecnico-di-torino-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/politecnico-di-torino-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/politecnico-di-torino/authentication/politecnico-di-torino-authentication.yml
  title: ''
  type: Authentication
  url: authentication/politecnico-di-torino-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.polito.it/en
- group: build
  title: ''
  type: GitHub
  url: https://github.com/polito
- group: company
  title: ''
  type: LinkedIn
  url: https://it.linkedin.com/school/politecnico-di-torino/
- group: other
  title: ''
  type: OpenData
  url: https://www.polito.it/open-data
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/polito/api-spec
- group: commercial
  href: https://artifacts.apis.io/politecnico-di-torino/plans/politecnico-di-torino-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/politecnico-di-torino-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/politecnico-di-torino/rate-limits/politecnico-di-torino-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/politecnico-di-torino-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/politecnico-di-torino/finops/politecnico-di-torino-finops.yml
  title: ''
  type: FinOps
  url: finops/politecnico-di-torino-finops.yml
- group: other
  href: https://artifacts.apis.io/politecnico-di-torino/review.yml
  title: ''
  type: Review
  url: review.yml
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/polito/api-spec
- group: docs
  title: Polito Students API (upstream, master)
  type: OpenAPI
  url: https://raw.githubusercontent.com/polito/api-spec/master/dist/clients/student/openapi.yaml
- group: docs
  title: Polito Faculty API (upstream, master)
  type: OpenAPI
  url: https://raw.githubusercontent.com/polito/api-spec/master/dist/clients/faculty/openapi.yaml
- group: other
  title: ''
  type: IdentityFederation
  url: https://idp.polito.it/idp/shibboleth
- group: other
  title: ''
  type: ResearchRepository
  url: https://iris.polito.it/
- group: learn
  title: ''
  type: CourseCatalog
  url: https://www.polito.it/en/education
- group: operate
  title: ''
  type: Status
  url: https://status.polito.it/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.polito.it/en/privacy
- group: design
  href: https://artifacts.apis.io/politecnico-di-torino/conformance/politecnico-di-torino-conformance.yml
  title: ''
  type: x-conformance
  url: conformance/politecnico-di-torino-conformance.yml
- group: other
  title: HPC@PoliTO academic computing service
  type: ResearchComputing
  url: https://hpc.polito.it/
- group: learn
  title: PoliTO teaching catalog search service (keyless JSON)
  type: CourseCatalog
  url: https://mypoli.polito.it/dotnet/ws_anagrafe/search_teachings.ashx?_lang=en&q=ingegneria
- group: other
  href: https://artifacts.apis.io/politecnico-di-torino/privacy/politecnico-di-torino-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/politecnico-di-torino-privacy-policy.yml
created: '2026-06-03'
description: 'Politecnico di Torino (PoliTO) is Italy''s oldest technical university, founded in Turin in 1859, with roughly 38,000 students across engineering, architecture and design. Unusually for this cohort, its programmable footprint is genuinely its own rather than a vendor''s: the university publishes the OpenAPI definition of the REST API behind its official student and faculty mobile applications in the verified @polito GitHub organisation (polito/api-spec, authored in TypeSpec and emitted as two client contracts, Polito Faculty API and Polito Students API), and the React Native apps that consume it are open-sourced under EUPL-1.2 in polito/rn-apps and polito/students-app. That API runs on the university''s own host, app.didattica.polito.it, and covers announcements, authentication with MFA, room and slot bookings, courses, lectures, news, people, places, exams, grades, degree offering, job offers, surveys, support tickets and the European Student Card. It is not a self-service
  developer programme: the production base path returns 403 to an anonymous caller, every operation is bearer authenticated against a PoliTO account, and no key can be requested by an outsider. Two further institution-operated machine-readable surfaces exist and are recorded here for the first time — a Shibboleth SAML 2.0 identity provider registered in IDEM GARR and eduGAIN since 2020, and an OAI-PMH 2.0 harvesting service over the IRIS research repository, the latter a CINECA tenant deployment rather than PoliTO engineering. A fourth institution-operated surface was found on 2026-08-30 and is the only one an outsider can actually call: four keyless JSON web services behind the polito.it site search — staff, departments and teachings at mypoli.polito.it/dotnet/ws_anagrafe and a campus room locator at legacyprod.polito.it — all returning HTTP 200 and real data with no credential, on hosts inside the university''s own GARR address space. They are undocumented and unversioned, PoliTO does
  not present them as a developer product, and the OpenAPI held here is derived from probing rather than published. The university also runs HPC@PoliTO, an academic computing service managed in-house, whose allocation process is entirely by email with no programmatic surface. The institutional open-data portal publishes downloadable datasets only, with no API behind it, and there is no data.polito.it or api.polito.it host in service.'
examples:
- key_count: 5
  name: Politecnico di Torino Getannouncements Example
  slug: politecnico-di-torino-getAnnouncements-example
- key_count: 5
  name: Politecnico di Torino Getexams Example
  slug: politecnico-di-torino-getExams-example
- key_count: 5
  name: Politecnico di Torino Getstudent Example
  slug: politecnico-di-torino-getStudent-example
finops:
- has_sources: true
  method: generated
  name: Politecnico di Torino Finops
  primary_unit: ''
  service_category: Education
  slug: politecnico-di-torino-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/politecnico-di-torino.png
json_schemas:
- name: Announcement
  property_count: 8
  slug: politecnico-di-torino-announcement
- name: BookExamRequest
  property_count: 4
  slug: politecnico-di-torino-book-exam-request
- name: Booking
  property_count: 9
  slug: politecnico-di-torino-booking
- name: BookingSeats
  property_count: 3
  slug: politecnico-di-torino-booking-seats
- name: BookingSlot
  property_count: 14
  slug: politecnico-di-torino-booking-slot
- name: BookingTopic
  property_count: 16
  slug: politecnico-di-torino-booking-topic
- name: Building
  property_count: 7
  slug: politecnico-di-torino-building
- name: CourseAssignment
  property_count: 8
  slug: politecnico-di-torino-course-assignment
- name: CourseNotices
  property_count: 4
  slug: politecnico-di-torino-course-notices
- name: Course
  property_count: 16
  slug: politecnico-di-torino-course
- name: CourseStatistics
  property_count: 11
  slug: politecnico-di-torino-course-statistics
- name: CreateBookingRequest
  property_count: 2
  slug: politecnico-di-torino-create-booking-request
- name: CreateTicketRequest
  property_count: 4
  slug: politecnico-di-torino-create-ticket-request
- name: Degree
  property_count: 14
  slug: politecnico-di-torino-degree
- name: DepartmentsResponse
  property_count: 6
  slug: politecnico-di-torino-departments-response
- name: EnrolMfaRequest
  property_count: 2
  slug: politecnico-di-torino-enrol-mfa-request
- name: EuropeanStudentCard
  property_count: 2
  slug: politecnico-di-torino-european-student-card
- name: ExamGrade
  property_count: 9
  slug: politecnico-di-torino-exam-grade
- name: Exam
  property_count: 17
  slug: politecnico-di-torino-exam
- name: FreeRoom
  property_count: 8
  slug: politecnico-di-torino-free-room
- name: Guide
  property_count: 6
  slug: politecnico-di-torino-guide
- name: Identity
  property_count: 4
  slug: politecnico-di-torino-identity
- name: JobOfferOverview
  property_count: 7
  slug: politecnico-di-torino-job-offer-overview
- name: JobOffer
  property_count: 17
  slug: politecnico-di-torino-job-offer
- name: Lecture
  property_count: 10
  slug: politecnico-di-torino-lecture
- name: LoginRequest
  property_count: 0
  slug: politecnico-di-torino-login-request
- name: Message
  property_count: 7
  slug: politecnico-di-torino-message
- name: MfaChallenge
  property_count: 4
  slug: politecnico-di-torino-mfa-challenge
- name: MfaStatusResponse
  property_count: 2
  slug: politecnico-di-torino-mfa-status-response
- name: NewsItemOverview
  property_count: 7
  slug: politecnico-di-torino-news-item-overview
- name: NewsItem
  property_count: 10
  slug: politecnico-di-torino-news-item
- name: Notification
  property_count: 6
  slug: politecnico-di-torino-notification
- name: OfferingCourse
  property_count: 10
  slug: politecnico-di-torino-offering-course
- name: OfferingResponse
  property_count: 2
  slug: politecnico-di-torino-offering-response
- name: PeopleResponse
  property_count: 2
  slug: politecnico-di-torino-people-response
- name: PersonOverview
  property_count: 5
  slug: politecnico-di-torino-person-overview
- name: Person
  property_count: 10
  slug: politecnico-di-torino-person
- name: PlaceOverview
  property_count: 9
  slug: politecnico-di-torino-place-overview
- name: Place
  property_count: 13
  slug: politecnico-di-torino-place
- name: ProvisionalGrade
  property_count: 18
  slug: politecnico-di-torino-provisional-grade
- name: ReplyTicketRequest
  property_count: 2
  slug: politecnico-di-torino-reply-ticket-request
- name: RescheduleExamRequest
  property_count: 3
  slug: politecnico-di-torino-reschedule-exam-request
- name: RoomList
  property_count: 0
  slug: politecnico-di-torino-room-list
- name: RootPlaceCategory
  property_count: 8
  slug: politecnico-di-torino-root-place-category
- name: Site
  property_count: 7
  slug: politecnico-di-torino-site
- name: Student
  property_count: 20
  slug: politecnico-di-torino-student
- name: Survey
  property_count: 14
  slug: politecnico-di-torino-survey
- name: TeachingsResponse
  property_count: 6
  slug: politecnico-di-torino-teachings-response
- name: TicketFAQ
  property_count: 3
  slug: politecnico-di-torino-ticket-faq
- name: TicketOverview
  property_count: 10
  slug: politecnico-di-torino-ticket-overview
- name: Ticket
  property_count: 12
  slug: politecnico-di-torino-ticket
- name: TicketTopic
  property_count: 3
  slug: politecnico-di-torino-ticket-topic
- name: UpdateBookingRequest
  property_count: 1
  slug: politecnico-di-torino-update-booking-request
- name: ValidateMfaRequest
  property_count: 4
  slug: politecnico-di-torino-validate-mfa-request
- name: VideoLecture
  property_count: 9
  slug: politecnico-di-torino-video-lecture
- name: VirtualClassroom
  property_count: 0
  slug: politecnico-di-torino-virtual-classroom
json_structures:
- name: Politecnico di Torino Exam Structure
  property_count: 17
  slug: politecnico-di-torino-exam-structure
- name: Politecnico di Torino Student Structure
  property_count: 20
  slug: politecnico-di-torino-student-structure
jsonld:
- class_count: 33
  name: Politecnico Di Torino Context
  property_count: 5
  slug: politecnico-di-torino-context
layout: provider
modified: '2026-10-06'
name: Politecnico di Torino
nav: Providers
network: true
overview: 'Politecnico di Torino publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Announcements API, Auth API, Bookings API, and 20 more. Tagged areas include Education, Higher Education, University, Technical University, and Italy.


  The Politecnico di Torino catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Politecnico di Torino''s developer surface includes authentication, GitHub presence, documentation, status page, and 40 more developer resources.'
plans:
- name: Politecnico di Torino Plans Pricing
  plan_count: 2
  slug: politecnico-di-torino-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 1
  name: Politecnico di Torino Rate Limits
  slug: politecnico-di-torino-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Politecnico di Torino — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: politecnico-di-torino-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: Politecnico di Torino API Rules
  rule_count: 6
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 4
  slug: politecnico-di-torino-rules
score:
  band: developing
  composite: 44.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.57
      facet: regulatory
      mean: 18.4
      score: 22.2
      weight: 0.15
    - against: base
      contribution: 4.52
      facet: open_source
      score: 85.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.21
  coverage:
    artifact_dirs: 33
    catalog_earned: 65.0
    catalog_earned_first_party: 0.0
    catalog_gap: 50.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 45.5
    contract_quality: 62.7
    developer_ergonomics: 22.7
    discoverability: 64.3
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - italy
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - italy-southern-europe
  open_source:
    applies: true
    score: 85.0
  previous_composite: 44.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 63.2
      total: 19
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 22.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/politecnico-di-torino/politecnico-di-torino-2026-06-20T191855.png
security:
- kind: authentication
  name: Politecnico di Torino Authentication
  slug: politecnico-di-torino-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Politecnico di Torino Domain Security
  slug: politecnico-di-torino-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: politecnico-di-torino-course-overview
  slug: politecnico-di-torino-course-overview
  url: https://artifacts.apis.io/politecnico-di-torino/skills/politecnico-di-torino-course-overview.md
- name: politecnico-di-torino-create-booking
  slug: politecnico-di-torino-create-booking
  url: https://artifacts.apis.io/politecnico-di-torino/skills/politecnico-di-torino-create-booking.md
- name: politecnico-di-torino-create-reply-close-ticket
  slug: politecnico-di-torino-create-reply-close-ticket
  url: https://artifacts.apis.io/politecnico-di-torino/skills/politecnico-di-torino-create-reply-close-ticket.md
- name: politecnico-di-torino-exam-booking
  slug: politecnico-di-torino-exam-booking
  url: https://artifacts.apis.io/politecnico-di-torino/skills/politecnico-di-torino-exam-booking.md
- name: politecnico-di-torino-manage-messages
  slug: politecnico-di-torino-manage-messages
  url: https://artifacts.apis.io/politecnico-di-torino/skills/politecnico-di-torino-manage-messages.md
slug: politecnico-di-torino
tags:
- Education
- Higher Education
- University
- Technical University
- Italy
- Course Catalog
- Research Data
- Identity Federation
- Open Data
- Mobile
- OpenAPI
website: https://www.polito.it/en
---
