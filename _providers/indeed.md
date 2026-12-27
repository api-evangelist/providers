---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: deployed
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
  score: 33.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Indeed Agentic Access
  operation_count: 12
  slug: indeed-agentic-access
  summary_line: 12 operations · 7 acting
api_count: 1
apis:
- description: Search for jobs by keyword, location, and other criteria. Returns job listings with details including title, company, location, and description. This API is deprecated and not available for new integr
  name: Indeed Job Search API
  slug: job-search
- description: Monetize your website by displaying Indeed job listings. Earn revenue through cost-per-click advertising.
  name: Indeed Publisher API
  slug: publisher
- description: Allow job seekers to apply to your jobs directly through Indeed with a streamlined application process. Supports screener questions, EEO compliance for US employers, and disposition data integration.
  name: Indeed Apply API
  slug: apply
- description: A GraphQL API that enables ATS partners to send disposition data for Indeed Apply and non-Indeed Apply jobs to Indeed, tracking application status changes through various stages of the hiring process.
  name: Indeed Disposition Sync API
  slug: disposition-sync
- description: A GraphQL API used to get information about and manage an employer's sponsored job campaigns on Indeed, including campaign creation, budget management, and performance insights.
  name: Indeed Sponsored Jobs API
  slug: sponsored-jobs
- description: Allows partners to list and update job postings on Indeed, including adding metadata to ATS-sourced jobs for improved quality and sponsorship grouping, and subscribing to jobs lifecycle events via web
  name: Indeed Job Update API
  slug: job-update
- description: Stream real-time server-sent events (SSE) to enable front-end applications to update instantly, supporting event filtering, deduplication, and latency tracking.
  name: Indeed Real-time API
  slug: real-time
- description: A GraphQL API for scheduling, updating, retrieving information about, and canceling virtual interview events with job candidates. This API is deprecated.
  name: Indeed Interview API
  slug: interview
- description: A GraphQL API for creating and updating employer entities on Indeed and the Indeed PLUS platform.
  name: Indeed Employer Data API
  slug: employer-data
- description: Tracks candidate events such as job application page visits and completed applications from Indeed to your site. Provides data for reporting, analytics dashboards, and apply-based bidding algorithms.
  name: Indeed Conversion Tracking API
  slug: conversion-tracking
- description: Part of the Candidate Sync APIs, this API allows ATS partners to register employers for Candidate Sync integration.
  name: Indeed Employer Registration API
  slug: employer-registration
- description: Part of the Candidate Sync APIs, this API enables ATS partners to get candidate and application information from Indeed on behalf of employers.
  name: Indeed Retrieve Candidates API
  slug: retrieve-candidates
- baseURL: https://api.indeed.com
  baseurl_source: declared
  description: Operations for retrieving and managing candidate applications. Part of the Candidate Sync APIs, these endpoints enable ATS partners to fetch candidate and application data from Indeed on behalf of reg
  name: Indeed Candidates API
  phrasing_intents:
  - id: listCandidates
    intent: List candidates who applied to my jobs
    question: Which candidates have applied to the jobs I posted?
  - id: getCandidate
    intent: Get a candidate's application details
    question: What did a particular candidate apply for and what did they say on the screener?
  - id: updateCandidateDisposition
    intent: Change a candidate's application status
    question: How do I move a candidate to the next stage in my hiring pipeline?
  phrasing_ops: 3
  slug: indeed-candidates-api
- baseURL: https://api.indeed.com
  baseurl_source: declared
  description: Operations for creating and managing employer profiles on Indeed. Employer entities must be created before job postings can be associated with them. Supports global attributes such as employer name an
  name: Indeed Employers API
  phrasing_intents:
  - id: createEmployer
    intent: Create an employer
    question: How do I create an employer before posting jobs?
  - id: getEmployer
    intent: Get an employer
    question: What details are stored for an employer?
  - id: updateEmployer
    intent: Update an employer
    question: Can I change an employer's name after it's created?
  - id: registerEmployerForCandidateSync
    intent: Register an employer for candidate sync
    question: How do I enable candidate sync for an employer?
  phrasing_ops: 4
  slug: indeed-employers-api
- baseURL: https://api.indeed.com
  baseurl_source: declared
  description: Operations for creating, updating, expiring, and retrieving job postings on Indeed. Supports qualifications, working hours, salary, benefits, employer information, and Indeed Apply configuration.
  name: Indeed Jobs API
  phrasing_intents:
  - id: createJobPostings
    intent: Create job postings
    question: How do I post a new job on Indeed from my ATS?
  - id: getJobPosting
    intent: Get a job posting
    question: What are the details of one job posting on Indeed?
  - id: updateJobPosting
    intent: Update a job posting
    question: How do I change the description or salary of a job posting I already posted?
  - id: expireJobPosting
    intent: Close a job posting
    question: How do I close a job posting so it stops showing in search results?
  - id: listEmployerJobPostings
    intent: List an employer's job postings
    question: Which jobs has a particular employer posted on Indeed?
  phrasing_ops: 5
  slug: indeed-jobs-api
artifact_total: 185
collections:
- collection_type: postman
  name: Indeed Employer Candidates API
  slug: postman-indeed-candidates-api
- collection_type: postman
  name: Indeed Employer Candidates Employers API
  slug: postman-indeed-employers-api
- collection_type: postman
  name: Indeed Employer Candidates Jobs API
  slug: postman-indeed-jobs-api
- collection_type: open
  name: Indeed Employer Candidates API
  slug: open-indeed-candidates-api
- collection_type: open
  name: Indeed Employer API
  slug: open-indeed-employer-api
- collection_type: open
  name: Indeed Employer Candidates Employers API
  slug: open-indeed-employers-api
- collection_type: open
  name: Indeed Employer Candidates Jobs API
  slug: open-indeed-jobs-api
common:
- group: auth
  href: https://artifacts.apis.io/indeed/well-known/indeed-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/indeed-docs-security.txt
- group: auth
  href: https://artifacts.apis.io/indeed/well-known/indeed-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/indeed-security.txt
- group: operate
  href: https://artifacts.apis.io/indeed/rate-limits/indeed-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/indeed-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/indeed/rules/indeed-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/indeed-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/indeed/rules/indeed-rules.yml
  title: ''
  type: Spectral
  url: rules/indeed-rules.yml
- group: design
  href: https://artifacts.apis.io/indeed/rules/indeed-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/indeed-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/indeed/json-ld/indeed-employer-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/indeed-employer-context.jsonld
- group: design
  href: https://artifacts.apis.io/indeed/vocabulary/indeed-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/indeed-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/indeed/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/indeed/data-model/indeed-data-model.yml
  title: ''
  type: DataModel
  url: data-model/indeed-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://www.indeed.com/legal?hl=en&from=gnav-homepage#ivrp
- group: design
  href: https://artifacts.apis.io/indeed/errors/indeed-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/indeed-problem-types.yml
- group: design
  href: https://artifacts.apis.io/indeed/conformance/indeed-conformance.yml
  title: ''
  type: Conformance
  url: conformance/indeed-conformance.yml
- group: other
  href: https://artifacts.apis.io/indeed/overlays/indeed-candidates-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/indeed-candidates-api-phrasing-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/indeed/well-known/indeed-apis-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/indeed-apis-security.txt
- group: agent
  href: https://artifacts.apis.io/indeed/well-known/indeed-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/indeed-well-known.yml
- group: other
  href: https://artifacts.apis.io/indeed/hosts/indeed-hosts.yml
  title: ''
  type: Hosts
  url: hosts/indeed-hosts.yml
- group: build
  href: https://artifacts.apis.io/indeed/integrations/indeed-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/indeed-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/indeed/vendors/indeed-vendors.yml
  title: ''
  type: Vendors
  url: vendors/indeed-vendors.yml
- group: build
  href: https://artifacts.apis.io/indeed/packages/indeed-packages.yml
  title: ''
  type: SDKs
  url: packages/indeed-packages.yml
- group: build
  href: https://artifacts.apis.io/indeed/packages/indeed-packages.yml
  title: ''
  type: Packages
  url: packages/indeed-packages.yml
- group: auth
  href: https://artifacts.apis.io/indeed/security/indeed-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/indeed-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/indeed/plans/indeed-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/indeed-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/indeed/finops/indeed-finops.yml
  title: ''
  type: FinOps
  url: finops/indeed-finops.yml
- group: other
  href: https://artifacts.apis.io/indeed/capabilities/indeed-capability-edges.yml
  title: Indeed Business Capability Map
  type: CapabilityMap
  url: capabilities/indeed-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.indeed.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/indeed/overview
- group: agent
  href: https://artifacts.apis.io/indeed/agentic-access/indeed-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/indeed-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/indeed/security/indeed-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/indeed-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/indeed/authentication/indeed-authentication.yml
  title: ''
  type: Authentication
  url: authentication/indeed-authentication.yml
- group: auth
  href: https://artifacts.apis.io/indeed/scopes/indeed-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/indeed-scopes.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://opensource.indeedeng.io/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.indeed.com
- group: operate
  title: ''
  type: Support
  url: https://support.indeed.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://engineering.indeedblog.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/indeedeng
- group: other
  title: ''
  type: X
  url: https://twitter.com/indeedeng
- group: operate
  title: ''
  type: RateLimits
  url: https://opensource.indeedeng.io/api-documentation/docs/rate-limits
- group: auth
  title: ''
  type: Authentication
  url: https://docs.indeed.com/authorization/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.indeed.com/getstarted/
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://docs.indeed.com/release-notes/
- group: start
  title: ''
  type: Sandbox
  url: https://docs.indeed.com/getstarted/simulated-graphql-environment
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/indeed-com/
coverage:
  checked: '2026-12-09'
  detail: Documentation pages return HTTP 403, preventing access to specs.
  evidence:
  - status: 403
    url: https://docs.indeed.com/api/conversion-tracking-api/conversion-tracking-api
  reason: auth-required
  state: gated
created: '2025-01-01'
description: Indeed is the world's largest job site, connecting millions of job seekers with employers across industries and locations worldwide. Indeed offers a suite of APIs for applicant tracking systems, job boards, and hiring platforms to integrate with its employment ecosystem.
examples:
- key_count: 6
  name: Indeed Createemployer Example
  slug: indeed-createemployer-example
- key_count: 6
  name: Indeed Createjobpostings Example
  slug: indeed-createjobpostings-example
- key_count: 6
  name: Indeed Employer Address Example
  slug: indeed-employer-address-example
- key_count: 3
  name: Indeed Employer Api Error Example
  slug: indeed-employer-api-error-example
- key_count: 2
  name: Indeed Employer Benefit Example
  slug: indeed-employer-benefit-example
- key_count: 13
  name: Indeed Employer Candidate Example
  slug: indeed-employer-candidate-example
- key_count: 2
  name: Indeed Employer Candidate List Example
  slug: indeed-employer-candidate-list-example
- key_count: 3
  name: Indeed Employer Country Specific Attributes Example
  slug: indeed-employer-country-specific-attributes-example
- key_count: 1
  name: Indeed Employer Create Job Posting Input Example
  slug: indeed-employer-create-job-posting-input-example
- key_count: 3
  name: Indeed Employer Create Job Posting Payload Example
  slug: indeed-employer-create-job-posting-payload-example
- key_count: 4
  name: Indeed Employer Disposition Update Example
  slug: indeed-employer-disposition-update-example
- key_count: 4
  name: Indeed Employer Eeo Responses Example
  slug: indeed-employer-eeo-responses-example
- key_count: 3
  name: Indeed Employer Employer Attributes Example
  slug: indeed-employer-employer-attributes-example
- key_count: 5
  name: Indeed Employer Employer Example
  slug: indeed-employer-employer-example
- key_count: 4
  name: Indeed Employer Employer Registration Example
  slug: indeed-employer-employer-registration-example
- key_count: 4
  name: Indeed Employer Indeed Apply Config Example
  slug: indeed-employer-indeed-apply-config-example
- key_count: 6
  name: Indeed Employer Job Location Example
  slug: indeed-employer-job-location-example
- key_count: 13
  name: Indeed Employer Job Posting Example
  slug: indeed-employer-job-posting-example
- key_count: 2
  name: Indeed Employer Job Posting List Example
  slug: indeed-employer-job-posting-list-example
- key_count: 2
  name: Indeed Employer Job Source Example
  slug: indeed-employer-job-source-example
- key_count: 3
  name: Indeed Employer Locale Specific Attributes Example
  slug: indeed-employer-locale-specific-attributes-example
- key_count: 4
  name: Indeed Employer Page Info Example
  slug: indeed-employer-page-info-example
- key_count: 2
  name: Indeed Employer Patch Employer Input Example
  slug: indeed-employer-patch-employer-input-example
- key_count: 2
  name: Indeed Employer Patch Employer Payload Example
  slug: indeed-employer-patch-employer-payload-example
- key_count: 3
  name: Indeed Employer Qualification Example
  slug: indeed-employer-qualification-example
- key_count: 3
  name: Indeed Employer Resume Example
  slug: indeed-employer-resume-example
- key_count: 3
  name: Indeed Employer Resume File Example
  slug: indeed-employer-resume-file-example
- key_count: 4
  name: Indeed Employer Salary Example
  slug: indeed-employer-salary-example
- key_count: 5
  name: Indeed Employer Screener Question Example
  slug: indeed-employer-screener-question-example
- key_count: 3
  name: Indeed Employer Screener Question Response Example
  slug: indeed-employer-screener-question-response-example
- key_count: 3
  name: Indeed Employer Working Hours Example
  slug: indeed-employer-working-hours-example
- key_count: 6
  name: Indeed Updatecandidatedisposition Example
  slug: indeed-updatecandidatedisposition-example
features:
- description: Search millions of job listings by keyword, location, salary, and other criteria across industries worldwide.
  name: Job Search and Discovery
- description: Post and syndicate job listings from ATS platforms to Indeed's marketplace with automated synchronization.
  name: Job Posting and Syndication
- description: Retrieve and manage candidate applications, track disposition status, and sync hiring data with ATS systems.
  name: Candidate Management
- description: Create and manage pay-per-click sponsored job campaigns with budget controls and performance analytics.
  name: Sponsored Job Campaigns
- description: Enable one-click job applications directly through Indeed with screener questions and EEO compliance.
  name: Indeed Apply Integration
- description: Track candidate events from Indeed to employer sites for analytics, reporting, and bidding optimization.
  name: Conversion Tracking
- description: Stream server-sent events for instant application updates and job lifecycle notifications.
  name: Real-Time Event Streaming
finops:
- has_sources: true
  method: generated
  name: Indeed Finops
  primary_unit: click
  service_category: Recruiting + Job Advertising
  slug: indeed-finops
  template: false
graphqls:
- description: A GraphQL API that enables ATS partners to create, upsert, expire, and get status for job postings on Indeed. Supports qualifications, working hours, salary, benefits, and employer information.
  name: Indeed GraphQL API
  slug: indeed-graphql
image: https://www.indeed.com/images/indeed-logo.png
integrations:
- description: Native ATS integration for job posting synchronization and candidate data exchange with Greenhouse.
  name: Greenhouse
- description: Pre-built integration for posting jobs and retrieving candidate applications through Lever ATS.
  name: Lever
- description: Enterprise integration for syncing job postings and candidate data with Workday Recruiting.
  name: Workday
- description: Integration for job distribution and candidate management through iCIMS talent acquisition platform.
  name: iCIMS
- description: Connector for job posting and candidate synchronization with SAP SuccessFactors Recruiting.
  name: SAP SuccessFactors
- description: Integration for distributing jobs and managing candidates through Oracle Taleo ATS.
  name: Oracle Taleo
json_schemas:
- name: Address
  property_count: 6
  slug: indeed-address
- name: ApiError
  property_count: 3
  slug: indeed-apierror
- name: Benefit
  property_count: 2
  slug: indeed-benefit
- name: CandidateList
  property_count: 3
  slug: indeed-candidate-list
- name: Indeed Candidate
  property_count: 19
  slug: indeed-candidate
- name: CandidateList
  property_count: 3
  slug: indeed-candidatelist
- name: CountrySpecificAttributes
  property_count: 4
  slug: indeed-countryspecificattributes
- name: CreateJobPostingInput
  property_count: 1
  slug: indeed-create-job-posting-input
- name: CreateJobPostingPayload
  property_count: 3
  slug: indeed-create-job-posting-payload
- name: CreateJobPostingInput
  property_count: 1
  slug: indeed-createjobpostinginput
- name: CreateJobPostingPayload
  property_count: 3
  slug: indeed-createjobpostingpayload
- name: DispositionUpdate
  property_count: 4
  slug: indeed-disposition-update
- name: DispositionUpdate
  property_count: 4
  slug: indeed-dispositionupdate
- name: EeoResponses
  property_count: 4
  slug: indeed-eeoresponses
- name: Address
  property_count: 6
  slug: indeed-employer-address
- name: ApiError
  property_count: 3
  slug: indeed-employer-api-error
- name: Benefit
  property_count: 2
  slug: indeed-employer-benefit
- name: CandidateList
  property_count: 2
  slug: indeed-employer-candidate-list
- name: Candidate
  property_count: 13
  slug: indeed-employer-candidate
- name: CountrySpecificAttributes
  property_count: 3
  slug: indeed-employer-country-specific-attributes
- name: CreateJobPostingInput
  property_count: 1
  slug: indeed-employer-create-job-posting-input
- name: CreateJobPostingPayload
  property_count: 3
  slug: indeed-employer-create-job-posting-payload
- name: DispositionUpdate
  property_count: 4
  slug: indeed-employer-disposition-update
- name: EeoResponses
  property_count: 4
  slug: indeed-employer-eeo-responses
- name: EmployerAttributes
  property_count: 3
  slug: indeed-employer-employer-attributes
- name: EmployerRegistration
  property_count: 4
  slug: indeed-employer-employer-registration
- name: Employer
  property_count: 5
  slug: indeed-employer-employer
- name: IndeedApplyConfig
  property_count: 4
  slug: indeed-employer-indeed-apply-config
- name: JobLocation
  property_count: 6
  slug: indeed-employer-job-location
- name: JobPostingList
  property_count: 2
  slug: indeed-employer-job-posting-list
- name: JobPosting
  property_count: 13
  slug: indeed-employer-job-posting
- name: JobSource
  property_count: 2
  slug: indeed-employer-job-source
- name: LocaleSpecificAttributes
  property_count: 3
  slug: indeed-employer-locale-specific-attributes
- name: PageInfo
  property_count: 4
  slug: indeed-employer-page-info
- name: PatchEmployerInput
  property_count: 2
  slug: indeed-employer-patch-employer-input
- name: PatchEmployerPayload
  property_count: 2
  slug: indeed-employer-patch-employer-payload
- name: Qualification
  property_count: 3
  slug: indeed-employer-qualification
- name: EmployerRegistration
  property_count: 4
  slug: indeed-employer-registration
- name: ResumeFile
  property_count: 3
  slug: indeed-employer-resume-file
- name: Resume
  property_count: 3
  slug: indeed-employer-resume
- name: Salary
  property_count: 4
  slug: indeed-employer-salary
- name: Employer
  property_count: 6
  slug: indeed-employer
- name: ScreenerQuestionResponse
  property_count: 3
  slug: indeed-employer-screener-question-response
- name: ScreenerQuestion
  property_count: 5
  slug: indeed-employer-screener-question
- name: WorkingHours
  property_count: 3
  slug: indeed-employer-working-hours
- name: EmployerAttributes
  property_count: 3
  slug: indeed-employerattributes
- name: EmployerRegistration
  property_count: 4
  slug: indeed-employerregistration
- name: IndeedApplyConfig
  property_count: 4
  slug: indeed-indeedapplyconfig
- name: JobPostingList
  property_count: 3
  slug: indeed-job-posting-list
- name: JobPosting
  property_count: 18
  slug: indeed-job-posting
- name: JobLocation
  property_count: 6
  slug: indeed-joblocation
- name: JobPosting
  property_count: 18
  slug: indeed-jobposting
- name: JobPostingList
  property_count: 3
  slug: indeed-jobpostinglist
- name: JobSource
  property_count: 2
  slug: indeed-jobsource
- name: LocaleSpecificAttributes
  property_count: 3
  slug: indeed-localespecificattributes
- name: PageInfo
  property_count: 4
  slug: indeed-pageinfo
- name: PatchEmployerInput
  property_count: 3
  slug: indeed-patch-employer-input
- name: PatchEmployerPayload
  property_count: 3
  slug: indeed-patch-employer-payload
- name: PatchEmployerInput
  property_count: 3
  slug: indeed-patchemployerinput
- name: PatchEmployerPayload
  property_count: 3
  slug: indeed-patchemployerpayload
- name: Qualification
  property_count: 3
  slug: indeed-qualification
- name: Resume
  property_count: 4
  slug: indeed-resume
- name: ResumeFile
  property_count: 3
  slug: indeed-resumefile
- name: Salary
  property_count: 4
  slug: indeed-salary
- name: ScreenerQuestion
  property_count: 5
  slug: indeed-screenerquestion
- name: ScreenerQuestionResponse
  property_count: 3
  slug: indeed-screenerquestionresponse
- name: WorkingHours
  property_count: 3
  slug: indeed-workinghours
json_structures:
- name: Indeed Employer Address Structure
  property_count: 6
  slug: indeed-employer-address-structure
- name: Indeed Employer Api Error Structure
  property_count: 3
  slug: indeed-employer-api-error-structure
- name: Indeed Employer Benefit Structure
  property_count: 2
  slug: indeed-employer-benefit-structure
- name: Indeed Employer Candidate List Structure
  property_count: 2
  slug: indeed-employer-candidate-list-structure
- name: Indeed Employer Candidate Structure
  property_count: 13
  slug: indeed-employer-candidate-structure
- name: Indeed Employer Country Specific Attributes Structure
  property_count: 3
  slug: indeed-employer-country-specific-attributes-structure
- name: Indeed Employer Create Job Posting Input Structure
  property_count: 1
  slug: indeed-employer-create-job-posting-input-structure
- name: Indeed Employer Create Job Posting Payload Structure
  property_count: 3
  slug: indeed-employer-create-job-posting-payload-structure
- name: Indeed Employer Disposition Update Structure
  property_count: 4
  slug: indeed-employer-disposition-update-structure
- name: Indeed Employer Eeo Responses Structure
  property_count: 4
  slug: indeed-employer-eeo-responses-structure
- name: Indeed Employer Employer Attributes Structure
  property_count: 3
  slug: indeed-employer-employer-attributes-structure
- name: Indeed Employer Employer Registration Structure
  property_count: 4
  slug: indeed-employer-employer-registration-structure
- name: Indeed Employer Employer Structure
  property_count: 5
  slug: indeed-employer-employer-structure
- name: Indeed Employer Indeed Apply Config Structure
  property_count: 4
  slug: indeed-employer-indeed-apply-config-structure
- name: Indeed Employer Job Location Structure
  property_count: 6
  slug: indeed-employer-job-location-structure
- name: Indeed Employer Job Posting List Structure
  property_count: 2
  slug: indeed-employer-job-posting-list-structure
- name: Indeed Employer Job Posting Structure
  property_count: 13
  slug: indeed-employer-job-posting-structure
- name: Indeed Employer Job Source Structure
  property_count: 2
  slug: indeed-employer-job-source-structure
- name: Indeed Employer Locale Specific Attributes Structure
  property_count: 3
  slug: indeed-employer-locale-specific-attributes-structure
- name: Indeed Employer Page Info Structure
  property_count: 4
  slug: indeed-employer-page-info-structure
- name: Indeed Employer Patch Employer Input Structure
  property_count: 2
  slug: indeed-employer-patch-employer-input-structure
- name: Indeed Employer Patch Employer Payload Structure
  property_count: 2
  slug: indeed-employer-patch-employer-payload-structure
- name: Indeed Employer Qualification Structure
  property_count: 3
  slug: indeed-employer-qualification-structure
- name: Indeed Employer Resume File Structure
  property_count: 3
  slug: indeed-employer-resume-file-structure
- name: Indeed Employer Resume Structure
  property_count: 3
  slug: indeed-employer-resume-structure
- name: Indeed Employer Salary Structure
  property_count: 4
  slug: indeed-employer-salary-structure
- name: Indeed Employer Screener Question Response Structure
  property_count: 3
  slug: indeed-employer-screener-question-response-structure
- name: Indeed Employer Screener Question Structure
  property_count: 5
  slug: indeed-employer-screener-question-structure
- name: Indeed Employer Working Hours Structure
  property_count: 3
  slug: indeed-employer-working-hours-structure
- name: Indeed Structure
  property_count: 0
  slug: indeed-structure
jsonld:
- class_count: 0
  name: Indeed Context
  property_count: 14
  slug: indeed-context
- class_count: 0
  name: Indeed Employer Context
  property_count: 0
  slug: indeed-employer-context
layout: provider
modified: '2026-05-19'
name: Indeed
nav: Providers
network: true
overview: 'Indeed publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Candidates API, Employers API, Jobs API, and 12 more. Tagged areas include Careers, Employment, Hiring, Job Search, and Job.


  The Indeed catalog on APIs.io includes 2 JSON-LD contexts and 3 Spectral governance rulesets.


  Indeed''s developer surface includes authentication, support, engineering blog, getting-started guide, release notes, sandbox, and 37 more developer resources.'
plans:
- name: Indeed Plans Pricing
  plan_count: 2
  slug: indeed-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 1
  name: Indeed Rate Limits
  slug: indeed-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Indeed — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: indeed-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: Indeed API Rules
  rule_count: 73
  severity_counts:
    error: 70
    hint: 0
    info: 1
    warn: 2
  slug: indeed-rules
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: Indeed API Rules
  rule_count: 18
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 9
  slug: indeed-spectral-rules
scopes:
- name: Indeed Scopes
  scope_count: 3
  slug: indeed-scopes
  summary_line: 3 scopes · clientCredentials
score:
  band: strong
  composite: 55.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 18.8
      score: 33.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.67
  coverage:
    artifact_dirs: 38
    catalog_earned: 70.0
    catalog_earned_first_party: 0.0
    catalog_gap: 45.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 31.8
    contract_quality: 78.8
    developer_ergonomics: 63.4
    discoverability: 83.9
    operational_transparency: 40.5
  previous_composite: 55.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 33.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/indeed/indeed-2026-06-20T183344.png
security:
- kind: authentication
  name: Indeed Authentication
  slug: indeed-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Indeed Domain Security
  slug: indeed-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Indeed Vulnerability Disclosure
  slug: indeed-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: indeed-employer-workflow
  slug: indeed-employer-workflow
  url: https://artifacts.apis.io/indeed/skills/indeed-employer-workflow.md
- name: indeed-job-posting-workflow
  slug: indeed-job-posting-workflow
  url: https://artifacts.apis.io/indeed/skills/indeed-job-posting-workflow.md
slug: indeed
tags:
- Careers
- Employment
- Hiring
- Job Search
- Job
- Recruiting
use_cases:
- description: Automatically distribute job postings from applicant tracking systems to Indeed's marketplace with real-time synchronization.
  name: ATS Job Distribution
- description: Retrieve and manage candidates through the hiring pipeline with disposition tracking and status updates.
  name: Candidate Pipeline Management
- description: Track campaign performance, application conversions, and ROI across sponsored and organic job listings.
  name: Recruitment Marketing Analytics
- description: Create and manage employer profiles on Indeed to attract candidates with company information and branding.
  name: Employer Branding
- description: Scale recruitment operations with automated job posting, candidate retrieval, and application processing.
  name: High-Volume Hiring
website: https://www.indeed.com/
---
