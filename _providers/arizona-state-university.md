---
access_model:
  confidence: high
  label: Free · No registration (institution-operated read surfaces)
  onboarding: unknown
  pricing: free
  public: true
  source:
  - authentication
  - probe
  trial: false
  try_now: true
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    pagination_ratio: false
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
  score: 23.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 1
  name: Arizona State University Agentic Access
  operation_count: 110
  slug: arizona-state-university-agentic-access
  summary_line: 110 operations · 1 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: 'ASU''s own Shibboleth Identity Provider, entityID urn:mace:incommon:asu.edu, asserting the scope asu.edu. ASU publishes the signed entity descriptor from its own host at shibboleth2.asu.edu (200, 1559 '
  name: ASU Shibboleth SAML 2.0 Identity Provider
  slug: shibboleth-idp
- description: ASU's registration in the InCommon Federation, retrievable as signed SAML metadata from the InCommon MDQ service and flowing onward into eduGAIN. This is the federation-operated copy of the record who
  name: InCommon Federation registration (urn:mace:incommon:asu.edu)
  slug: incommon-federation-registration
- description: The ASU Library Research Data Repository runs on the open-source Dataverse platform, on ASU's own host, from an ASU-local build — /api/info/version returns "6.11 asu-6.11-oai-rights". The native Datav
  name: ASU Library Research Data Repository API (Dataverse)
  slug: dataverse-api
- description: OAI-PMH 2.0 metadata harvesting endpoint for the ASU Library Research Data Repository. repositoryName "ASU Library Research Data Repository Dataverse OAI Archive", adminEmail dataverse@asu.edu, earlie
  name: ASU Research Data Repository OAI-PMH
  slug: dataverse-oai
- description: OAI-PMH 2.0 endpoint for KEEP, the ASU Library digital repository, running on Islandora that ASU Library builds and deploys itself in public at github.com/asulibraries (islandora-repo, "ASU Digital Re
  name: ASU Library KEEP OAI-PMH
  slug: keep-oai
- description: OAI-PMH 2.0 endpoint for PRISM, ASU Library's second Islandora digital-collections repository. repositoryName "ASU Library | PRISM", adminEmail digitalrepository@asu.edu, earliestDatestamp 2011-05-11,
  name: ASU Library PRISM OAI-PMH
  slug: prism-oai
- description: ASU's own course, class and subject search API, running at eadvs-cscc-catalog-api.apps.asu.edu/catalog-microservices/api/v1 and consumed by the public class-search single-page application at catalog.a
  name: ASU Course Catalog microservices API
  slug: course-catalog-api
- description: ASU's internal data-platform API gateway, the issuer of the OAuth scopes the course-catalog application requests (scopes/acad-plan/read, scopes/person/read, scopes/principal/read). The host is live an
  name: myASU Data Platform API (api.myasuplat-dpl.asu.edu)
  slug: myasu-data-platform
- description: ASU operates an enterprise single sign-on service using the Central Authentication Service (CAS) protocol for authenticating ASURITE accounts across university web applications. A bare GET returns a s
  name: ASU WebAuth (CAS single sign-on)
  slug: sso-cas
- description: ASU is a DataCite member (provider symbol ASU, memberType consortium_organization, created 2020-09-22) and mints DOIs through the institutional repository account ASU.ASUL, "Arizona State University L
  name: DataCite membership and repository registration
  slug: datacite-registration
- description: ASU is a Crossref member, id 37851, primary-name "Arizona State University", located in Tempe, AZ, depositing under DOI prefix 10.58875 with 351 DOIs registered as of 2026-09-01. Recorded as a registr
  name: Crossref membership (member 37851)
  slug: crossref-registration
- description: ASU's Research Organization Registry record, ror.org/03efmqc40, established 1885, status active, domain asu.edu, carrying 11 Crossref Funder IDs, GRID grid.215654.1 and two ISNIs. A registry membershi
  name: ROR organization record (03efmqc40)
  slug: ror-registration
- baseURL: https://shibboleth2.asu.edu/idp/shibboleth
  baseurl_source: declared
  description: Operations related to student academic plans
  name: Arizona State University Academic Plan API
  slug: arizona-state-university-academic-plan-api
- baseURL: https://shibboleth2.asu.edu/idp/shibboleth
  baseurl_source: declared
  description: Operations related to academic status reports
  name: Arizona State University Academic Status Report API
  slug: arizona-state-university-academic-status-report-api
- baseURL: https://shibboleth2.asu.edu/idp/shibboleth
  baseurl_source: declared
  description: Operations related to advising notes
  name: Arizona State University Advising Note API
  slug: arizona-state-university-advising-note-api
- baseURL: https://shibboleth2.asu.edu/idp/shibboleth
  baseurl_source: declared
  description: Operations related to ASU Sync class overrides
  name: Arizona State University ASU Sync Class Override API
  slug: arizona-state-university-asu-sync-class-override-api
- baseURL: https://shibboleth2.asu.edu/idp/shibboleth
  baseurl_source: declared
  description: Operations related to class instances and instructors
  name: Arizona State University Class API
  slug: arizona-state-university-class-api
- baseURL: https://shibboleth2.asu.edu/idp/shibboleth
  baseurl_source: declared
  description: Operations related to various codesets
  name: Arizona State University Codeset API
  slug: arizona-state-university-codeset-api
- baseURL: https://shibboleth2.asu.edu/idp/shibboleth
  baseurl_source: declared
  description: Operations related to course offerings
  name: Arizona State University Course API
  slug: arizona-state-university-course-api
- baseURL: https://shibboleth2.asu.edu/idp/shibboleth
  baseurl_source: declared
  description: Operations related to credit by exam records
  name: Arizona State University Credit By Exam API
  slug: arizona-state-university-credit-by-exam-api
- baseURL: https://shibboleth2.asu.edu/idp/shibboleth
  baseurl_source: declared
  description: Operations related to student degree records
  name: Arizona State University Degree API
  slug: arizona-state-university-degree-api
- baseURL: https://shibboleth2.asu.edu/idp/shibboleth
  baseurl_source: declared
  description: Operations related to student enrollments
  name: Arizona State University Enrollment API
  slug: arizona-state-university-enrollment-api
- baseURL: https://shibboleth2.asu.edu/idp/shibboleth
  baseurl_source: declared
  description: Operations related to parent/guest access records
  name: Arizona State University Guest Access API
  slug: arizona-state-university-guest-access-api
- baseURL: https://shibboleth2.asu.edu/idp/shibboleth
  baseurl_source: declared
  description: Operations related to LMS user announcements
  name: Arizona State University LMS User Announcement API
  slug: arizona-state-university-lms-user-announcement-api
- baseURL: https://shibboleth2.asu.edu/idp/shibboleth
  baseurl_source: declared
  description: Operations related to LMS user assignments
  name: Arizona State University LMS User Assignment API
  slug: arizona-state-university-lms-user-assignment-api
- baseURL: https://shibboleth2.asu.edu/idp/shibboleth
  baseurl_source: declared
  description: Operations related to mailing address records
  name: Arizona State University Mailing Address API
  slug: arizona-state-university-mailing-address-api
- baseURL: https://shibboleth2.asu.edu/idp/shibboleth
  baseurl_source: declared
  description: Operations related to the current authenticated user
  name: Arizona State University Me API
  slug: arizona-state-university-me-api
- baseURL: https://shibboleth2.asu.edu/idp/shibboleth
  baseurl_source: declared
  description: Operations related to person records
  name: Arizona State University Person API
  slug: arizona-state-university-person-api
- baseURL: https://shibboleth2.asu.edu/idp/shibboleth
  baseurl_source: declared
  description: Operations related to phone records
  name: Arizona State University Phone API
  slug: arizona-state-university-phone-api
- baseURL: https://shibboleth2.asu.edu/idp/shibboleth
  baseurl_source: declared
  description: Endpoints for retrieving posted transfer work for students.
  name: Arizona State University Posted Transfer Work API
  slug: arizona-state-university-posted-transfer-work-api
- baseURL: https://shibboleth2.asu.edu/idp/shibboleth
  baseurl_source: declared
  description: Operations related to user principals and identities
  name: Arizona State University Principal API
  slug: arizona-state-university-principal-api
- baseURL: https://shibboleth2.asu.edu/idp/shibboleth
  baseurl_source: declared
  description: Operations related to PeopleSoft user role memberships
  name: Arizona State University PS User Role Membership API
  slug: arizona-state-university-ps-user-role-membership-api
- baseURL: https://shibboleth2.asu.edu/idp/shibboleth
  baseurl_source: declared
  description: Operations related to received transfer work records
  name: Arizona State University Received Transfer Work API
  slug: arizona-state-university-received-transfer-work-api
- baseURL: https://shibboleth2.asu.edu/idp/shibboleth
  baseurl_source: declared
  description: Operations related to SCAP partner data
  name: Arizona State University SCAP Partner API
  slug: arizona-state-university-scap-partner-api
- baseURL: https://shibboleth2.asu.edu/idp/shibboleth
  baseurl_source: declared
  description: Operations related to service indicator records
  name: Arizona State University Service Indicator API
  slug: arizona-state-university-service-indicator-api
- baseURL: https://shibboleth2.asu.edu/idp/shibboleth
  baseurl_source: declared
  description: Operations related to service subscriptions
  name: Arizona State University Service Subscription API
  slug: arizona-state-university-service-subscription-api
- baseURL: https://shibboleth2.asu.edu/idp/shibboleth
  baseurl_source: declared
  description: Operations related to student career terms
  name: Arizona State University Student Career Term API
  slug: arizona-state-university-student-career-term-api
- baseURL: https://shibboleth2.asu.edu/idp/shibboleth
  baseurl_source: declared
  description: Operations related to student group memberships
  name: Arizona State University Student Group Membership API
  slug: arizona-state-university-student-group-membership-api
- baseURL: https://shibboleth2.asu.edu/idp/shibboleth
  baseurl_source: declared
  description: Endpoints for retrieving Suncard photos for students.
  name: Arizona State University Suncard Photo API
  slug: arizona-state-university-suncard-photo-api
- baseURL: https://shibboleth2.asu.edu/idp/shibboleth
  baseurl_source: declared
  description: Operations related to visa and permit records
  name: Arizona State University Visa Permit API
  slug: arizona-state-university-visa-permit-api
- baseURL: https://shibboleth2.asu.edu/idp/shibboleth
  baseurl_source: declared
  description: Operations related to Zoom user information
  name: Arizona State University Zoom User API
  slug: arizona-state-university-zoom-user-api
artifact_total: 97
common:
- group: agent
  href: https://artifacts.apis.io/arizona-state-university/agentic-access/arizona-state-university-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/arizona-state-university-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/arizona-state-university/rules/arizona-state-university-rules.yml
  title: ''
  type: Spectral
  url: rules/arizona-state-university-rules.yml
- group: design
  href: https://artifacts.apis.io/arizona-state-university/json-ld/arizona-state-university-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/arizona-state-university-context.jsonld
- group: design
  href: https://artifacts.apis.io/arizona-state-university/vocabulary/arizona-state-university-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/arizona-state-university-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/arizona-state-university/data-model/arizona-state-university-data-model.yml
  title: ''
  type: DataModel
  url: data-model/arizona-state-university-data-model.yml
- group: design
  href: https://artifacts.apis.io/arizona-state-university/errors/arizona-state-university-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/arizona-state-university-problem-types.yml
- group: auth
  href: https://artifacts.apis.io/arizona-state-university/well-known/arizona-state-university-weblogin-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/arizona-state-university-weblogin-security.txt
- group: auth
  href: https://artifacts.apis.io/arizona-state-university/well-known/arizona-state-university-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/arizona-state-university-security.txt
- group: auth
  href: https://artifacts.apis.io/arizona-state-university/well-known/arizona-state-university-prism-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/arizona-state-university-prism-security.txt
- group: auth
  href: https://artifacts.apis.io/arizona-state-university/well-known/arizona-state-university-keep-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/arizona-state-university-keep-security.txt
- group: auth
  href: https://artifacts.apis.io/arizona-state-university/well-known/arizona-state-university-eadvs-cscc-catalog-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/arizona-state-university-eadvs-cscc-catalog-api-security.txt
- group: auth
  href: https://artifacts.apis.io/arizona-state-university/well-known/arizona-state-university-dataverse-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/arizona-state-university-dataverse-security.txt
- group: agent
  href: https://artifacts.apis.io/arizona-state-university/well-known/arizona-state-university-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/arizona-state-university-well-known.yml
- group: other
  href: https://artifacts.apis.io/arizona-state-university/hosts/arizona-state-university-hosts.yml
  title: ''
  type: Hosts
  url: hosts/arizona-state-university-hosts.yml
- group: build
  href: https://artifacts.apis.io/arizona-state-university/integrations/arizona-state-university-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/arizona-state-university-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/arizona-state-university/vendors/arizona-state-university-vendors.yml
  title: ''
  type: Vendors
  url: vendors/arizona-state-university-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.asu.edu/about/terms-of-use
- group: auth
  title: ''
  type: Security
  url: https://www.asu.edu/about/privacy/security
- group: other
  title: ''
  type: Leadership
  url: https://www.asu.edu/about/leadership
- group: docs
  title: ''
  type: Documentation
  url: https://docs.asu.edu/
- group: company
  title: ''
  type: Website
  url: https://www.asu.edu/
- group: company
  title: ''
  type: Blog
  url: https://news.asu.edu/
- group: company
  title: ''
  type: BlogRSS
  url: https://news.asu.edu/rss
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.asu.edu/privacy/
- group: operate
  title: ''
  type: Support
  url: https://links.asu.edu/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ASU
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/asulibraries
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/arizona-state-university/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/ASU
- group: auth
  href: https://artifacts.apis.io/arizona-state-university/authentication/arizona-state-university-authentication.yml
  title: ''
  type: Authentication
  url: authentication/arizona-state-university-authentication.yml
- group: other
  title: ''
  type: IdentityFederation
  url: https://mdq.incommon.org/entities/urn%3Amace%3Aincommon%3Aasu.edu
- group: other
  title: ''
  type: ResearchRepository
  url: https://lib.asu.edu/research/research-data-repository
- group: build
  title: ''
  type: LibraryCatalog
  url: https://lib.asu.edu/
- group: learn
  title: ''
  type: CourseCatalog
  url: https://catalog.apps.asu.edu/catalog/classes
- group: other
  title: ''
  type: AIPolicy
  url: https://provost.asu.edu/generative-ai
- group: build
  title: ''
  type: AITooling
  url: https://ai.asu.edu/ai-tools
- group: design
  href: https://artifacts.apis.io/arizona-state-university/conformance/arizona-state-university-conformance.yml
  title: ''
  type: Conformance
  url: conformance/arizona-state-university-conformance.yml
- group: auth
  href: https://artifacts.apis.io/arizona-state-university/security/arizona-state-university-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/arizona-state-university-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/arizona-state-university/security/arizona-state-university-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arizona-state-university-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/arizona-state-university/plans/arizona-state-university-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/arizona-state-university-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/arizona-state-university/rate-limits/arizona-state-university-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/arizona-state-university-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/arizona-state-university/finops/arizona-state-university-finops.yml
  title: ''
  type: FinOps
  url: finops/arizona-state-university-finops.yml
- group: other
  href: https://artifacts.apis.io/arizona-state-university/review.yml
  title: ''
  type: Review
  url: review.yml
- group: other
  href: https://artifacts.apis.io/arizona-state-university/privacy/arizona-state-university-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/arizona-state-university-privacy-policy.yml
created: '2026-06-03'
description: 'Arizona State University (ASU) is a large public research university based in Tempe, Arizona, United States, and one of the largest by enrolment in the country. Its programmable footprint is real but narrow, and almost none of it is presented as a developer product. ASU operates no public developer portal, no self-service API keys and no open data portal — api.asu.edu, data.asu.edu, open.asu.edu and developer.asu.edu do not resolve. What it does operate, verified by live probe on 2026-09-01, is an identity and metadata layer: a Shibboleth SAML 2.0 Identity Provider registered in the InCommon Federation under entityID urn:mace:incommon:asu.edu, serving its own signed metadata from shibboleth2.asu.edu; a CAS single sign-on service at weblogin.asu.edu; and THREE independent OAI-PMH 2.0 repositories on ASU''s own hosts — the Library Research Data Repository (a self-built Dataverse, build string asu-6.11-oai-rights, 104 datasets under DOI prefix 10.48349/ASU) plus KEEP and PRISM,
  the ASU Library Islandora deployments developed in public at github.com/asulibraries. ASU also runs its own course-catalog microservices API and a myASU data platform on its own hosts, but both are OAuth-gated and undocumented for outside developers. It is a registrant in DataCite (member ASU, repository ASU.ASUL), Crossref (member 37851, prefix 10.58875) and ROR (03efmqc40). No vendor contract is held under this slug: the repository software ASU runs is open source and self-hosted, and the specification for it belongs to the projects that wrote it, not to ASU.'
finops:
- has_sources: true
  method: generated
  name: Arizona State University Finops
  primary_unit: ''
  service_category: Education
  slug: arizona-state-university-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/arizona-state-university.png
json_schemas:
- name: AcadPlan
  property_count: 41
  slug: arizona-state-university-acad-plan
- name: AcademicStatusReport
  property_count: 12
  slug: arizona-state-university-academic-status-report
- name: AdmissionsApplicationFee
  property_count: 16
  slug: arizona-state-university-admissions-application-fee
- name: AdvisingNote
  property_count: 12
  slug: arizona-state-university-advising-note
- name: AsuSyncClassOverride
  property_count: 7
  slug: arizona-state-university-asu-sync-class-override
- name: AsuSyncClassOverridesByClassNumber
  property_count: 0
  slug: arizona-state-university-asu-sync-class-overrides-by-class-number
- name: AsuriteIdList
  property_count: 0
  slug: arizona-state-university-asurite-id-list
- name: ClassInstructorsByStrm
  property_count: 0
  slug: arizona-state-university-class-instructors-by-strm
- name: ClassListingEntry
  property_count: 0
  slug: arizona-state-university-class-listing-entry
- name: ClassResponseFull
  property_count: 48
  slug: arizona-state-university-class-response-full
- name: CodesetAcadPlan
  property_count: 65
  slug: arizona-state-university-codeset-acad-plan
- name: CodesetCollege
  property_count: 9
  slug: arizona-state-university-codeset-college
- name: CourseOfferingTerm
  property_count: 37
  slug: arizona-state-university-course-offering-term
- name: CreditByExam
  property_count: 37
  slug: arizona-state-university-credit-by-exam
- name: DegreeResponse
  property_count: 12
  slug: arizona-state-university-degree-response
- name: EmplidList
  property_count: 0
  slug: arizona-state-university-emplid-list
- name: EnrollmentByStrm
  property_count: 0
  slug: arizona-state-university-enrollment-by-strm
- name: EnrollmentResponseByClass
  property_count: 3
  slug: arizona-state-university-enrollment-response-by-class
- name: EnrollmentRoster
  property_count: 6
  slug: arizona-state-university-enrollment-roster
- name: ExternalOrganization
  property_count: 8
  slug: arizona-state-university-external-organization
- name: GuestAccess
  property_count: 21
  slug: arizona-state-university-guest-access
- name: LmsAnnouncementsByCourseId
  property_count: 0
  slug: arizona-state-university-lms-announcements-by-course-id
- name: LmsAssignmentsByCourseId
  property_count: 0
  slug: arizona-state-university-lms-assignments-by-course-id
- name: LmsUserAnnouncement
  property_count: 14
  slug: arizona-state-university-lms-user-announcement
- name: LmsUserAssignment
  property_count: 21
  slug: arizona-state-university-lms-user-assignment
- name: MailingAddress
  property_count: 15
  slug: arizona-state-university-mailing-address
- name: MailingAddressesByAddressTypeCode
  property_count: 0
  slug: arizona-state-university-mailing-addresses-by-address-type-code
- name: Me
  property_count: 6
  slug: arizona-state-university-me
- name: OnetCareerData
  property_count: 12
  slug: arizona-state-university-onet-career-data
- name: PatchRequest
  property_count: 5
  slug: arizona-state-university-patch-request
- name: Person
  property_count: 12
  slug: arizona-state-university-person
- name: Phone
  property_count: 8
  slug: arizona-state-university-phone
- name: PhonesByPhoneTypeCode
  property_count: 0
  slug: arizona-state-university-phones-by-phone-type-code
- name: PostedTransferWork
  property_count: 30
  slug: arizona-state-university-posted-transfer-work
- name: Principal
  property_count: 9
  slug: arizona-state-university-principal
- name: PsUserRoleMembership
  property_count: 2
  slug: arizona-state-university-ps-user-role-membership
- name: ReceivedTransferWork
  property_count: 12
  slug: arizona-state-university-received-transfer-work
- name: ScapPartner
  property_count: 15
  slug: arizona-state-university-scap-partner
- name: ServiceIndicator
  property_count: 13
  slug: arizona-state-university-service-indicator
- name: ServiceSubscription
  property_count: 10
  slug: arizona-state-university-service-subscription
- name: StudentCareerTerm
  property_count: 47
  slug: arizona-state-university-student-career-term
- name: StudentGroupMembership
  property_count: 6
  slug: arizona-state-university-student-group-membership
- name: SuncardPhotosByEmplid
  property_count: 0
  slug: arizona-state-university-suncard-photos-by-emplid
- name: TermCareer
  property_count: 6
  slug: arizona-state-university-term-career
- name: VisaPermit
  property_count: 7
  slug: arizona-state-university-visa-permit
- name: ZoomUser
  property_count: 12
  slug: arizona-state-university-zoom-user
- name: ZoomUsersByEmplid
  property_count: 0
  slug: arizona-state-university-zoom-users-by-emplid
jsonld:
- class_count: 11
  name: Arizona State University Context
  property_count: 2
  slug: arizona-state-university-context
layout: provider
modified: '2026-09-01'
name: Arizona State University
nav: Providers
network: true
overview: 'Arizona State University publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 41 APIs, including Academic Plan API, Academic Status Report API, Advising Note API, and 38 more. Tagged areas include University, Higher Education, Education, United States, and Arizona.


  The Arizona State University catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Arizona State University''s developer surface includes documentation, engineering blog, support, authentication, and 40 more developer resources.'
plans:
- name: Arizona State University Plans Pricing
  plan_count: 2
  slug: arizona-state-university-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 1
  name: Arizona State University Rate Limits
  slug: arizona-state-university-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Arizona State University API Rules
  rule_count: 50
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 8
  slug: arizona-state-university-rules
score:
  band: developing
  composite: 45.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 18.4
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.05
  coverage:
    artifact_dirs: 26
    catalog_earned: 63.8
    catalog_earned_first_party: 0.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 35.6
    contract_quality: 74.4
    developer_ergonomics: 27.9
    discoverability: 78.6
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 45.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 29
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/arizona-state-university/arizona-state-university-2026-06-20T172431.png
security:
- kind: authentication
  name: Arizona State University Authentication
  slug: arizona-state-university-authentication
  summary_line: saml2/cas/oauth2/none · 4 schemes
- kind: domain-security
  name: Arizona State University Domain Security
  slug: arizona-state-university-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Arizona State University Vulnerability Disclosure
  slug: arizona-state-university-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: arizona-state-university
tags:
- University
- Higher Education
- Education
- United States
- Arizona
- Public Research University
- Research Data
- Research Repository
- Identity Federation
- OAI-PMH
- Course Catalog
- Library
website: https://www.asu.edu/
---
