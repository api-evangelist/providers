---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 0
  name: Workday Recruiting Agentic Access
  operation_count: 49
  slug: workday-recruiting-agentic-access
  summary_line: 49 operations · 24 acting
api_count: 1
apis:
- description: SOAP-based web service providing comprehensive access to Workday Recruiting business services data for integration with talent management and applicant tracking systems. Includes over 120 operations c
  name: Workday Recruiting SOAP Web Services API
  slug: workday-recruiting-soap-web-services-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/api/recruiting/
  baseurl_source: declared
  description: To view and maintain Agent Definitions with the Agent System of Record.
  name: Workday Recruiting Agent Definition API
  phrasing_intents:
  - id: getAgentDefinition
    intent: Get a recruiter agent definition
    question: What Skills and Tools does a recruiter Agent Definition include?
  - id: postAgentDefinition
    intent: Create or update an agent definition
    question: How do I register an agent with Workday?
  phrasing_ops: 2
  slug: workday-recruiting-agentdefinition-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/api/recruiting/
  baseurl_source: declared
  description: Retrieve and manage pre-hire and applicant records, including high-volume applicant import operations.
  name: Workday Recruiting Applicants API
  phrasing_intents:
  - id: listApplicants
    intent: List pre-hire applicants
    question: Which applicants have gone through the recruiting pipeline?
  - id: importApplicants
    intent: Import applicants in bulk
    question: How do I load many applicants from an external system at once?
  phrasing_ops: 2
  slug: workday-recruiting-applicants-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/api/recruiting/
  baseurl_source: declared
  description: Submit and retrieve background check results and manage background check packages for candidate screening.
  name: Workday Recruiting Background Checks API
  phrasing_intents:
  - id: listBackgroundChecks
    intent: List background check results for candidates
    question: What background check results have been returned for a candidate?
  - id: submitBackgroundCheck
    intent: Submit a background check result
    question: How do I load a background check result from an external provider into Workday?
  - id: listBackgroundCheckPackages
    intent: List background check packages
    question: Which background check packages can I assign to a job requisition?
  phrasing_ops: 3
  slug: workday-recruiting-background-checks-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/api/recruiting/
  baseurl_source: declared
  description: Create, retrieve, and update candidate profiles including personal information, attachments, photos, and assessment data.
  name: Workday Recruiting Candidates API
  phrasing_intents:
  - id: listCandidates
    intent: List candidates
    question: Who has applied for a job in Workday Recruiting?
  - id: createCandidate
    intent: Add a candidate
    question: How do I add a new candidate to Workday Recruiting?
  - id: getCandidate
    intent: Get a candidate
    question: What contact details and applications are on file for a candidate?
  - id: updateCandidate
    intent: Update a candidate
    question: Can I correct a candidate's phone number or address?
  - id: listCandidateAttachments
    intent: List a candidate's attachments
    question: What resume or cover letter has a candidate uploaded?
  - id: addCandidateAttachment
    intent: Upload a candidate attachment
    question: How do I upload a candidate's resume?
  - id: getCandidatePhoto
    intent: Get a candidate's photo
    question: Can I download the photo a candidate uploaded?
  - id: updateCandidatePhoto
    intent: Upload or replace a candidate photo
    question: How do I replace a candidate's profile photo?
  phrasing_ops: 10
  slug: workday-recruiting-candidates-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/api/recruiting/
  baseurl_source: declared
  description: Manage recruiting configuration settings including questionnaires, assessment categories, veteran statuses, site brands, and regions.
  name: Workday Recruiting Configuration API
  phrasing_intents:
  - id: listJobPostingSites
    intent: List job posting sites
    question: Which internal and external job boards are configured for posting jobs?
  - id: listQuestionnaires
    intent: List recruiting questionnaires
    question: What screening questionnaires are set up for applicants?
  - id: listVeteranStatuses
    intent: List veteran status reference values
    question: What veteran status values are used for EEO reporting?
  phrasing_ops: 3
  slug: workday-recruiting-configuration-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/api/recruiting/
  baseurl_source: declared
  description: Manage evergreen requisitions used for ongoing hiring needs without a specific number of openings or close date.
  name: Workday Recruiting Evergreen Requisitions API
  phrasing_intents:
  - id: listEvergreenRequisitions
    intent: List evergreen requisitions
    question: Which requisitions are open for ongoing hiring without a set number of openings?
  - id: createEvergreenRequisition
    intent: Create an evergreen requisition
    question: How do I open a requisition for a role I keep hiring for?
  - id: getEvergreenRequisition
    intent: Get an evergreen requisition
    question: What job profile and hiring manager does an evergreen requisition have?
  - id: closeEvergreenRequisition
    intent: Close an evergreen requisition
    question: How do I close an evergreen requisition that has no pending events?
  phrasing_ops: 4
  slug: workday-recruiting-evergreen-requisitions-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/api/recruiting/
  baseurl_source: declared
  description: Schedule interviews, submit interview feedback, manage interview settings, and configure self-schedule calendars.
  name: Workday Recruiting Interviews API
  phrasing_intents:
  - id: listInterviews
    intent: List scheduled interviews
    question: Which interviews are scheduled for a particular job application?
  - id: scheduleInterview
    intent: Schedule an interview
    question: How do I schedule an interview for a candidate?
  - id: getInterview
    intent: Get an interview
    question: What are the details of a scheduled interview?
  - id: listInterviewFeedback
    intent: List feedback on an interview
    question: What did interviewers write as feedback on an interview?
  - id: submitInterviewFeedback
    intent: Submit interview feedback
    question: How do I rate a candidate after an interview?
  phrasing_ops: 5
  slug: workday-recruiting-interviews-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/api/recruiting/
  baseurl_source: declared
  description: Manage the lifecycle of job applications from submission through disposition, including stage movement and offer initiation.
  name: Workday Recruiting Job Applications API
  phrasing_intents:
  - id: listJobApplications
    intent: List job applications
    question: Which candidates have applied to a particular job requisition?
  - id: getJobApplication
    intent: Get a job application
    question: What stage is a specific candidate's application in?
  - id: moveCandidateStage
    intent: Move a candidate to another stage
    question: How do I advance a candidate to the next recruiting stage?
  - id: initiateOffer
    intent: Initiate an offer for a candidate
    question: How do I make an offer to a candidate who passed the interview?
  phrasing_ops: 4
  slug: workday-recruiting-job-applications-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/api/recruiting/
  baseurl_source: declared
  description: Post, update, and unpost jobs to internal and external career sites, and manage job posting site configurations.
  name: Workday Recruiting Job Postings API
  phrasing_intents:
  - id: listJobPostings
    intent: List job postings
    question: Which jobs are posted on our career sites right now?
  - id: getJobPosting
    intent: Get a job posting
    question: What qualifications and location does a particular job posting require?
  - id: updateJobPosting
    intent: Change a job posting's dates
    question: How do I extend the end date of a job posting?
  - id: postJob
    intent: Post a job to career sites
    question: How do I publish a job to our career sites?
  - id: unpostJob
    intent: Remove a job posting from career sites
    question: How do I take a job off our career sites without deleting it?
  phrasing_ops: 5
  slug: workday-recruiting-job-postings-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/api/recruiting/
  baseurl_source: declared
  description: Create, retrieve, edit, close, freeze, and manage job requisitions for open positions within Workday recruiting workflows.
  name: Workday Recruiting Job Requisitions API
  phrasing_intents:
  - id: listJobRequisitions
    intent: List job requisitions
    question: Which job requisitions are open for a given supervisory organization?
  - id: createJobRequisition
    intent: Create a job requisition
    question: How do I open a new requisition for a job profile?
  - id: getJobRequisition
    intent: Get a job requisition
    question: What are the hiring manager and recruiting status of a requisition?
  - id: editJobRequisition
    intent: Edit an open job requisition
    question: Can I change the number of openings on a requisition that is still open?
  - id: closeJobRequisition
    intent: Close a job requisition
    question: How do I close a requisition so no more applications come in?
  - id: manageJobRequisitionFreeze
    intent: Freeze or unfreeze a requisition
    question: Can I pause recruiting on a requisition without closing it?
  phrasing_ops: 6
  slug: workday-recruiting-job-requisitions-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/api/recruiting/
  baseurl_source: declared
  description: Create and manage positions and position restrictions within the position management staffing model.
  name: Workday Recruiting Positions API
  phrasing_intents:
  - id: listPositions
    intent: List positions and job requisitions
    question: Which positions are open and associated with job requisitions?
  - id: createPosition
    intent: Open a new position
    question: How do I open a new position for recruiting?
  phrasing_ops: 2
  slug: workday-recruiting-positions-api
- baseURL: https://wd2-impl-services1.workday.com/ccx/api/recruiting/
  baseurl_source: declared
  description: Manage recruiting agency relationships, agency users, and agency candidate submissions.
  name: Workday Recruiting Agencies API
  phrasing_intents:
  - id: listRecruitingAgencies
    intent: List recruiting agencies
    question: Which recruiting agencies are set up for external sourcing?
  - id: getRecruitingAgency
    intent: Get a recruiting agency
    question: What contact details and fee structure does a recruiting agency have?
  - id: submitAgencyCandidate
    intent: Submit a candidate from an agency
    question: How do I submit a candidate from a recruiting agency for a requisition?
  phrasing_ops: 3
  slug: workday-recruiting-recruiting-agencies-api
arazzos:
- description: Resolve a recruiting agency, submit one of its candidates to a requisition, and confirm the application.
  name: Workday Recruiting Agency Candidate Submission
  slug: workday-recruiting-agency-candidate-submission-workflow
- description: Confirm a target requisition, submit a bulk applicant import, and verify the loaded applicants.
  name: Workday Recruiting Bulk Applicant Import
  slug: workday-recruiting-bulk-applicant-import-workflow
- description: Confirm a requisition, unpost its active posting, then close the requisition.
  name: Workday Recruiting Close a Requisition and Unpost Its Jobs
  slug: workday-recruiting-close-requisition-and-unpost-workflow
- description: Find an open requisition, create the referred candidate, and submit the referral.
  name: Workday Recruiting Employee Referral
  slug: workday-recruiting-employee-referral-workflow
- description: Schedule an interview, capture feedback, and initiate an offer on a positive result.
  name: Workday Recruiting Interview to Offer
  slug: workday-recruiting-interview-to-offer-workflow
- description: Create a candidate, attach a resume, record an assessment, and read the profile back.
  name: Workday Recruiting Onboard a Candidate with Resume and Assessment
  slug: workday-recruiting-onboard-candidate-with-resume-workflow
- description: Create a job requisition, confirm it, then post its job to career sites.
  name: Workday Recruiting Create and Source a Job Requisition
  slug: workday-recruiting-post-and-source-requisition-workflow
- description: Find an application in review for a requisition, inspect it, and move it forward.
  name: Workday Recruiting Screen and Advance a Job Application
  slug: workday-recruiting-screen-and-advance-application-workflow
artifact_total: 178
collections:
- collection_type: postman
  name: Workday Recruiting REST API
  slug: postman-workday-recruiting-rest-api
- collection_type: open
  name: Workday Recruiting REST Applicants agentDefinition API
  slug: open-workday-recruiting-agentdefinition-api
- collection_type: open
  name: Workday Recruiting REST Applicants API
  slug: open-workday-recruiting-applicants-api
- collection_type: open
  name: Workday Recruiting REST Applicants Background Checks API
  slug: open-workday-recruiting-background-checks-api
- collection_type: open
  name: Workday Recruiting REST Applicants Candidates API
  slug: open-workday-recruiting-candidates-api
- collection_type: open
  name: Workday Recruiting REST Applicants Configuration API
  slug: open-workday-recruiting-configuration-api
- collection_type: open
  name: Workday Recruiting REST Applicants Evergreen Requisitions API
  slug: open-workday-recruiting-evergreen-requisitions-api
- collection_type: open
  name: Workday Recruiting REST Applicants Interviews API
  slug: open-workday-recruiting-interviews-api
- collection_type: open
  name: Workday Recruiting REST Applicants Job Applications API
  slug: open-workday-recruiting-job-applications-api
- collection_type: open
  name: Workday Recruiting REST Applicants Job Postings API
  slug: open-workday-recruiting-job-postings-api
- collection_type: open
  name: Workday Recruiting REST Applicants Job Requisitions API
  slug: open-workday-recruiting-job-requisitions-api
- collection_type: open
  name: Workday Recruiting REST Applicants Positions API
  slug: open-workday-recruiting-positions-api
- collection_type: open
  name: Workday Recruiting REST Applicants Recruiting Agencies API
  slug: open-workday-recruiting-recruiting-agencies-api
- collection_type: open
  name: Workday Recruiting REST API
  slug: open-workday-recruiting-rest-api
common:
- group: other
  href: https://artifacts.apis.io/workday-recruiting/wsdl/Recruiting.wsdl
  title: ''
  type: WSDL
  url: wsdl/Recruiting.wsdl
- group: operate
  href: https://artifacts.apis.io/workday-recruiting/rate-limits/workday-recruiting-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/workday-recruiting-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/workday-recruiting/rules/workday-recruiting-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/workday-recruiting-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/workday-recruiting/rules/workday-recruiting-rules.yml
  title: ''
  type: Spectral
  url: rules/workday-recruiting-rules.yml
- group: design
  href: https://artifacts.apis.io/workday-recruiting/rules/workday-recruiting-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/workday-recruiting-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/workday-recruiting/json-ld/workday-recruiting-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/workday-recruiting-context.jsonld
- group: design
  href: https://artifacts.apis.io/workday-recruiting/vocabulary/workday-recruiting-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/workday-recruiting-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/workday-recruiting/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/workday-recruiting/data-model/workday-recruiting-data-model.yml
  title: ''
  type: DataModel
  url: data-model/workday-recruiting-data-model.yml
- group: design
  href: https://artifacts.apis.io/workday-recruiting/conventions/workday-recruiting-conventions.yml
  title: ''
  type: Conventions
  url: conventions/workday-recruiting-conventions.yml
- group: design
  href: https://artifacts.apis.io/workday-recruiting/errors/workday-recruiting-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/workday-recruiting-problem-types.yml
- group: design
  href: https://artifacts.apis.io/workday-recruiting/conformance/workday-recruiting-conformance.yml
  title: ''
  type: Conformance
  url: conformance/workday-recruiting-conformance.yml
- group: other
  href: https://artifacts.apis.io/workday-recruiting/overlays/workday-recruiting-agentdefinition-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/workday-recruiting-agentdefinition-api-certification-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/workday-recruiting/llms/workday-recruiting-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/workday-recruiting-llms.txt
- group: auth
  href: https://artifacts.apis.io/workday-recruiting/well-known/workday-recruiting-explore-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/workday-recruiting-explore-security.txt
- group: agent
  href: https://artifacts.apis.io/workday-recruiting/well-known/workday-recruiting-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/workday-recruiting-well-known.yml
- group: other
  href: https://artifacts.apis.io/workday-recruiting/hosts/workday-recruiting-hosts.yml
  title: ''
  type: Hosts
  url: hosts/workday-recruiting-hosts.yml
- group: other
  href: https://artifacts.apis.io/workday-recruiting/vendors/workday-recruiting-vendors.yml
  title: ''
  type: Vendors
  url: vendors/workday-recruiting-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://signin.resourcecenter.workday.com/login/login.htm?fromURI=%2Fapp%2Fworkdayciam_workdaycommunity_1%2Fexk1lccolxpyQ8feC4x7%2Fsso%2Fsaml%3FSAMLRequest%3DfVJNb%252BIwEL3zKyrfiePwbQFSFna3SBRooXvYCzLO0FqN7dTjFPj3NUk%252FtiuVkQ%252Be8bznec8eotB5wdPSP5o7eC4BfeMqxFHnBnl1OCKlM9wKVMiN0IDcS75Ob%252BY8iWJeOOuttDn5D3YZJRDBeWVNDZtNR2S5%252BDlf%252Fp4ttoOk1Rr0uiBER7JYZp1OexD3xK4jEyZkfz%252FYtVg36bMa%252BgccBp4RCbSkUbMhljAz6IXxoR4n3SZLwtrEXd7u81bvbw2dBrHKCF%252FBH70vkFOK6sEoEzlAWzoJEowHFx2se8rEKZJWU1EU9C2XSujt%252B95qXRrlT1tG4fjEchlcORan2%252F4eJu1jjyJaenamvnz15tsPZTJlHi7btaubkF9vNqvmarne1CTpu40Ta7DU4NbgXpSE%252B7v5p6KPwb6oOE9ChUQyrpiG55xXzrnxReSQ%252Ftv6CS74Isw9m65sruSpqp%252Fjl3Va%252BO%252FlsYhVFZU191UrBy1UnmZZeAIkHzxpntvDxIHwMCLelUCu6LhRD%252FP1%252F45fAQ%253D%253D%26RelayState%3Dhttps%253A%252F%252Fcommunity.workday.com%252Ftrust%252Fstatus
- group: commercial
  href: https://artifacts.apis.io/workday-recruiting/plans/workday-recruiting-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/workday-recruiting-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/workday-recruiting/finops/workday-recruiting-finops.yml
  title: ''
  type: FinOps
  url: finops/workday-recruiting-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.workday.com/
- group: agent
  href: https://artifacts.apis.io/workday-recruiting/agentic-access/workday-recruiting-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/workday-recruiting-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/workday-recruiting/security/workday-recruiting-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/workday-recruiting-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/workday-recruiting/security/workday-recruiting-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/workday-recruiting-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/workday-recruiting/authentication/workday-recruiting-authentication.yml
  title: ''
  type: Authentication
  url: authentication/workday-recruiting-authentication.yml
- group: auth
  href: https://artifacts.apis.io/workday-recruiting/scopes/workday-recruiting-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/workday-recruiting-scopes.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/workday-recruiting/overview
- group: design
  href: https://artifacts.apis.io/workday-recruiting/arazzo/workday-recruiting-agency-candidate-submission-workflow.yml
  title: Workday Recruiting Agency Candidate Submission
  type: Arazzo
  url: arazzo/workday-recruiting-agency-candidate-submission-workflow.yml
- group: design
  href: https://artifacts.apis.io/workday-recruiting/arazzo/workday-recruiting-bulk-applicant-import-workflow.yml
  title: Workday Recruiting Bulk Applicant Import
  type: Arazzo
  url: arazzo/workday-recruiting-bulk-applicant-import-workflow.yml
- group: design
  href: https://artifacts.apis.io/workday-recruiting/arazzo/workday-recruiting-close-requisition-and-unpost-workflow.yml
  title: Workday Recruiting Close a Requisition and Unpost Its Jobs
  type: Arazzo
  url: arazzo/workday-recruiting-close-requisition-and-unpost-workflow.yml
- group: design
  href: https://artifacts.apis.io/workday-recruiting/arazzo/workday-recruiting-employee-referral-workflow.yml
  title: Workday Recruiting Employee Referral
  type: Arazzo
  url: arazzo/workday-recruiting-employee-referral-workflow.yml
- group: design
  href: https://artifacts.apis.io/workday-recruiting/arazzo/workday-recruiting-interview-to-offer-workflow.yml
  title: Workday Recruiting Interview to Offer
  type: Arazzo
  url: arazzo/workday-recruiting-interview-to-offer-workflow.yml
- group: design
  href: https://artifacts.apis.io/workday-recruiting/arazzo/workday-recruiting-onboard-candidate-with-resume-workflow.yml
  title: Workday Recruiting Onboard a Candidate with Resume and Assessment
  type: Arazzo
  url: arazzo/workday-recruiting-onboard-candidate-with-resume-workflow.yml
- group: design
  href: https://artifacts.apis.io/workday-recruiting/arazzo/workday-recruiting-post-and-source-requisition-workflow.yml
  title: Workday Recruiting Create and Source a Job Requisition
  type: Arazzo
  url: arazzo/workday-recruiting-post-and-source-requisition-workflow.yml
- group: design
  href: https://artifacts.apis.io/workday-recruiting/arazzo/workday-recruiting-screen-and-advance-application-workflow.yml
  title: Workday Recruiting Screen and Advance a Job Application
  type: Arazzo
  url: arazzo/workday-recruiting-screen-and-advance-application-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://community.workday.com
- group: docs
  title: ''
  type: Documentation
  url: https://community.workday.com/api
- group: auth
  title: ''
  type: Authentication
  url: https://community.workday.com/sites/default/files/file-hosting/restapi/index.html#authentication
- group: start
  title: ''
  type: Console
  url: https://developer.workday.com/about
- group: company
  title: ''
  type: Blog
  url: https://blog.workday.com/en-us/application-development.html
- group: operate
  title: ''
  type: StatusPage
  url: https://community.workday.com/trust/status
- group: operate
  title: ''
  type: Support
  url: https://www.workday.com/en-us/services/support.html
- group: start
  title: ''
  type: Signup
  url: https://resourcecenter.workday.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.workday.com/en-us/legal.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.workday.com/en-us/privacy.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Workday
- group: build
  title: Workday Everywhere SDK
  type: Tools
  url: https://www.npmjs.com/package/@workday/everywhere
- group: build
  title: Workday Canvas Kit
  type: Tools
  url: https://github.com/Workday/canvas-kit
- group: build
  title: Workday Extend JavaScript Example
  type: CodeExamples
  url: https://github.com/Workday/extend-js-example
- group: other
  title: ''
  type: Marketplace
  url: https://marketplace.workday.com/en-US/home
- group: company
  title: ''
  type: Partners
  url: https://www.workday.com/en-us/company/partners/overview.html
- group: design
  href: https://artifacts.apis.io/workday-recruiting/rules/workday-recruiting-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/workday-recruiting-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/workday-recruiting/vocabulary/workday-recruiting-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/workday-recruiting-vocabulary.yaml
- group: other
  href: https://artifacts.apis.io/workday-recruiting/privacy/workday-recruiting-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/workday-recruiting-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/workday-recruiting/compliance/workday-recruiting-compliance.yml
  title: ''
  type: Attestations
  url: compliance/workday-recruiting-compliance.yml
created: '2024-01-01'
description: APIs for Workday's cloud-based recruiting and talent acquisition solution, providing programmatic access to job requisitions, candidate management, applications, interviews, job postings, and hiring workflows.
examples:
- key_count: 8
  name: Recruiting Rest Api Applicant Example
  slug: recruiting-rest-api-applicant-example
- key_count: 6
  name: Recruiting Rest Api Applicant Import Example
  slug: recruiting-rest-api-applicant-import-example
- key_count: 6
  name: Recruiting Rest Api Attachment Example
  slug: recruiting-rest-api-attachment-example
- key_count: 5
  name: Recruiting Rest Api Background Check Create Example
  slug: recruiting-rest-api-background-check-create-example
- key_count: 7
  name: Recruiting Rest Api Background Check Example
  slug: recruiting-rest-api-background-check-example
- key_count: 5
  name: Recruiting Rest Api Background Check Package Example
  slug: recruiting-rest-api-background-check-package-example
- key_count: 6
  name: Recruiting Rest Api Candidate Assessment Example
  slug: recruiting-rest-api-candidate-assessment-example
- key_count: 6
  name: Recruiting Rest Api Candidate Create Example
  slug: recruiting-rest-api-candidate-create-example
- key_count: 13
  name: Recruiting Rest Api Candidate Example
  slug: recruiting-rest-api-candidate-example
- key_count: 4
  name: Recruiting Rest Api Evergreen Requisition Create Example
  slug: recruiting-rest-api-evergreen-requisition-create-example
- key_count: 9
  name: Recruiting Rest Api Evergreen Requisition Example
  slug: recruiting-rest-api-evergreen-requisition-example
- key_count: 8
  name: Recruiting Rest Api Interview Create Example
  slug: recruiting-rest-api-interview-create-example
- key_count: 10
  name: Recruiting Rest Api Interview Example
  slug: recruiting-rest-api-interview-example
- key_count: 3
  name: Recruiting Rest Api Interview Feedback Create Example
  slug: recruiting-rest-api-interview-feedback-create-example
- key_count: 6
  name: Recruiting Rest Api Interview Feedback Example
  slug: recruiting-rest-api-interview-feedback-example
- key_count: 9
  name: Recruiting Rest Api Job Application Example
  slug: recruiting-rest-api-job-application-example
- key_count: 13
  name: Recruiting Rest Api Job Posting Example
  slug: recruiting-rest-api-job-posting-example
- key_count: 5
  name: Recruiting Rest Api Job Posting Site Example
  slug: recruiting-rest-api-job-posting-site-example
- key_count: 13
  name: Recruiting Rest Api Job Requisition Create Example
  slug: recruiting-rest-api-job-requisition-create-example
- key_count: 20
  name: Recruiting Rest Api Job Requisition Example
  slug: recruiting-rest-api-job-requisition-example
- key_count: 5
  name: Recruiting Rest Api Offer Create Example
  slug: recruiting-rest-api-offer-create-example
- key_count: 9
  name: Recruiting Rest Api Offer Example
  slug: recruiting-rest-api-offer-example
- key_count: 7
  name: Recruiting Rest Api Position Create Example
  slug: recruiting-rest-api-position-create-example
- key_count: 11
  name: Recruiting Rest Api Position Example
  slug: recruiting-rest-api-position-example
- key_count: 5
  name: Recruiting Rest Api Questionnaire Example
  slug: recruiting-rest-api-questionnaire-example
- key_count: 7
  name: Recruiting Rest Api Recruiting Agency Example
  slug: recruiting-rest-api-recruiting-agency-example
- key_count: 2
  name: Recruiting Rest Api Reference Example
  slug: recruiting-rest-api-reference-example
- key_count: 3
  name: Recruiting Rest Api Veteran Status Example
  slug: recruiting-rest-api-veteran-status-example
features:
- description: Create, edit, close, freeze, and reopen job requisitions for open positions, with full lifecycle and approval workflow support.
  name: Job Requisition Management
- description: Manage ongoing requisitions used for continuous hiring needs without a specific number of openings or close date.
  name: Evergreen Requisitions
- description: Create, retrieve, and update candidate profiles including personal information, attachments, photos, and assessment data.
  name: Candidate Management
- description: Manage applications from submission through disposition, including stage movement, advancement, and offer initiation.
  name: Job Application Lifecycle
- description: Post, update, and unpost jobs to internal and external career sites and manage job posting site brands and configurations.
  name: Job Posting Distribution
- description: Schedule interviews, submit interview feedback, configure interview settings, and manage self-schedule calendars.
  name: Interview Scheduling
- description: Submit and retrieve background check results and manage background check packages for candidate screening.
  name: Background Check Integration
- description: Manage agency relationships, agency users, and agency candidate submissions tied to job requisitions.
  name: Recruiting Agency Workflows
- description: Bulk applicant import operations to support high-volume hiring and third-party sourcing pipelines.
  name: High-Volume Applicant Import
- description: Create and manage positions and position restrictions within the position management staffing model.
  name: Position Management
- description: Manage recruiting configuration including questionnaires, assessment categories, veteran statuses, site brands, and regions.
  name: Recruiting Configuration
- description: Standards-based OAuth 2.0 authentication for secure programmatic access to recruiting data.
  name: OAuth 2.0 Authentication
- description: Comprehensive SOAP web services with over 120 recruiting operations for deep enterprise integration.
  name: SOAP Web Services
finops:
- has_sources: false
  method: generated
  name: Workday Recruiting Finops
  primary_unit: request
  service_category: API
  slug: workday-recruiting-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/workday-recruiting.png
integrations:
- description: Native integration with Workday Human Capital Management for seamless transition from candidate to employee.
  name: Workday HCM
- description: Connect with LinkedIn Recruiter and LinkedIn Job Postings for sourcing and posting workflows.
  name: LinkedIn Talent Solutions
- description: Distribute Workday job postings to Indeed and ingest applications back into Workday.
  name: Indeed
- description: Background check integration for criminal, employment, and education verification.
  name: HireRight
- description: Background screening, drug testing, and identity verification integration.
  name: Sterling
- description: Technical assessment integration for engineering and developer hiring pipelines.
  name: HackerRank
- description: Self-schedule interview integration for candidate-driven scheduling.
  name: Calendly
- description: Calendar and meeting integration for interview scheduling and coordination.
  name: Microsoft Outlook and Teams
- description: Calendar and meeting integration for interview scheduling.
  name: Google Workspace
- description: E-signature integration for offer letter and onboarding document workflows.
  name: DocuSign
- description: Pre-built integrations with talent acquisition vendors listed in the Workday Marketplace.
  name: Workday Marketplace Partners
json_schemas:
- name: ApplicantImport
  property_count: 6
  slug: recruiting-rest-api-applicant-import
- name: Applicant
  property_count: 8
  slug: recruiting-rest-api-applicant
- name: Attachment
  property_count: 6
  slug: recruiting-rest-api-attachment
- name: BackgroundCheckCreate
  property_count: 5
  slug: recruiting-rest-api-background-check-create
- name: BackgroundCheckPackage
  property_count: 5
  slug: recruiting-rest-api-background-check-package
- name: BackgroundCheck
  property_count: 7
  slug: recruiting-rest-api-background-check
- name: CandidateAssessment
  property_count: 6
  slug: recruiting-rest-api-candidate-assessment
- name: CandidateCreate
  property_count: 6
  slug: recruiting-rest-api-candidate-create
- name: Candidate
  property_count: 13
  slug: recruiting-rest-api-candidate
- name: EvergreenRequisitionCreate
  property_count: 4
  slug: recruiting-rest-api-evergreen-requisition-create
- name: EvergreenRequisition
  property_count: 9
  slug: recruiting-rest-api-evergreen-requisition
- name: InterviewCreate
  property_count: 8
  slug: recruiting-rest-api-interview-create
- name: InterviewFeedbackCreate
  property_count: 3
  slug: recruiting-rest-api-interview-feedback-create
- name: InterviewFeedback
  property_count: 6
  slug: recruiting-rest-api-interview-feedback
- name: Interview
  property_count: 10
  slug: recruiting-rest-api-interview
- name: JobApplication
  property_count: 9
  slug: recruiting-rest-api-job-application
- name: JobPosting
  property_count: 13
  slug: recruiting-rest-api-job-posting
- name: JobPostingSite
  property_count: 5
  slug: recruiting-rest-api-job-posting-site
- name: JobRequisitionCreate
  property_count: 13
  slug: recruiting-rest-api-job-requisition-create
- name: JobRequisition
  property_count: 20
  slug: recruiting-rest-api-job-requisition
- name: OfferCreate
  property_count: 5
  slug: recruiting-rest-api-offer-create
- name: Offer
  property_count: 9
  slug: recruiting-rest-api-offer
- name: PositionCreate
  property_count: 7
  slug: recruiting-rest-api-position-create
- name: Position
  property_count: 11
  slug: recruiting-rest-api-position
- name: Questionnaire
  property_count: 5
  slug: recruiting-rest-api-questionnaire
- name: RecruitingAgency
  property_count: 7
  slug: recruiting-rest-api-recruiting-agency
- name: Reference
  property_count: 2
  slug: recruiting-rest-api-reference
- name: VeteranStatus
  property_count: 3
  slug: recruiting-rest-api-veteran-status
- name: agentCardAndTools_a5967cb3b88b10001f7a6900b0d90000
  property_count: 18
  slug: workday-recruiting-agent-card-and-tools-a5967cb3b88b10001f7a6900b0d90000
json_structures:
- name: Recruiting Rest Api Applicant Import Structure
  property_count: 6
  slug: recruiting-rest-api-applicant-import-structure
- name: Recruiting Rest Api Applicant Structure
  property_count: 8
  slug: recruiting-rest-api-applicant-structure
- name: Recruiting Rest Api Attachment Structure
  property_count: 6
  slug: recruiting-rest-api-attachment-structure
- name: Recruiting Rest Api Background Check Create Structure
  property_count: 5
  slug: recruiting-rest-api-background-check-create-structure
- name: Recruiting Rest Api Background Check Package Structure
  property_count: 5
  slug: recruiting-rest-api-background-check-package-structure
- name: Recruiting Rest Api Background Check Structure
  property_count: 7
  slug: recruiting-rest-api-background-check-structure
- name: Recruiting Rest Api Candidate Assessment Structure
  property_count: 6
  slug: recruiting-rest-api-candidate-assessment-structure
- name: Recruiting Rest Api Candidate Create Structure
  property_count: 6
  slug: recruiting-rest-api-candidate-create-structure
- name: Recruiting Rest Api Candidate Structure
  property_count: 13
  slug: recruiting-rest-api-candidate-structure
- name: Recruiting Rest Api Evergreen Requisition Create Structure
  property_count: 4
  slug: recruiting-rest-api-evergreen-requisition-create-structure
- name: Recruiting Rest Api Evergreen Requisition Structure
  property_count: 9
  slug: recruiting-rest-api-evergreen-requisition-structure
- name: Recruiting Rest Api Interview Create Structure
  property_count: 8
  slug: recruiting-rest-api-interview-create-structure
- name: Recruiting Rest Api Interview Feedback Create Structure
  property_count: 3
  slug: recruiting-rest-api-interview-feedback-create-structure
- name: Recruiting Rest Api Interview Feedback Structure
  property_count: 6
  slug: recruiting-rest-api-interview-feedback-structure
- name: Recruiting Rest Api Interview Structure
  property_count: 10
  slug: recruiting-rest-api-interview-structure
- name: Recruiting Rest Api Job Application Structure
  property_count: 9
  slug: recruiting-rest-api-job-application-structure
- name: Recruiting Rest Api Job Posting Site Structure
  property_count: 5
  slug: recruiting-rest-api-job-posting-site-structure
- name: Recruiting Rest Api Job Posting Structure
  property_count: 13
  slug: recruiting-rest-api-job-posting-structure
- name: Recruiting Rest Api Job Requisition Create Structure
  property_count: 13
  slug: recruiting-rest-api-job-requisition-create-structure
- name: Recruiting Rest Api Job Requisition Structure
  property_count: 20
  slug: recruiting-rest-api-job-requisition-structure
- name: Recruiting Rest Api Offer Create Structure
  property_count: 5
  slug: recruiting-rest-api-offer-create-structure
- name: Recruiting Rest Api Offer Structure
  property_count: 9
  slug: recruiting-rest-api-offer-structure
- name: Recruiting Rest Api Position Create Structure
  property_count: 7
  slug: recruiting-rest-api-position-create-structure
- name: Recruiting Rest Api Position Structure
  property_count: 11
  slug: recruiting-rest-api-position-structure
- name: Recruiting Rest Api Questionnaire Structure
  property_count: 5
  slug: recruiting-rest-api-questionnaire-structure
- name: Recruiting Rest Api Recruiting Agency Structure
  property_count: 7
  slug: recruiting-rest-api-recruiting-agency-structure
- name: Recruiting Rest Api Reference Structure
  property_count: 2
  slug: recruiting-rest-api-reference-structure
- name: Recruiting Rest Api Veteran Status Structure
  property_count: 3
  slug: recruiting-rest-api-veteran-status-structure
jsonld:
- class_count: 31
  name: Workday Recruiting Context
  property_count: 93
  slug: workday-recruiting-context
- class_count: 31
  name: Workday Recruiting Rest Api Context
  property_count: 99
  slug: workday-recruiting-rest-api-context
layout: provider
modified: '2026-09-16'
name: Workday Recruiting
nav: Providers
network: true
overview: 'Workday Recruiting publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Agent Definition API, Applicants API, Background Checks API, and 10 more. Tagged areas include HCM, Human Resources, Recruiting, Software-as-a-Service, and Talent Acquisition.


  The Workday Recruiting catalog on APIs.io includes 2 JSON-LD contexts and 3 Spectral governance rulesets.


  Workday Recruiting''s developer surface includes authentication, developer portal, documentation, developer console, engineering blog, support, signup flow, and 49 more developer resources.'
plans:
- name: Workday Recruiting Plans Pricing
  plan_count: 3
  slug: workday-recruiting-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 5
  name: Workday Recruiting Rate Limits
  slug: workday-recruiting-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Workday Recruiting — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: workday-recruiting-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 113
  extends:
  - spectral:oas
  name: Workday Recruiting API Rules
  rule_count: 72
  severity_counts:
    error: 56
    hint: 0
    info: 2
    warn: 14
  slug: workday-recruiting-rules
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: Workday Recruiting API Rules
  rule_count: 73
  severity_counts:
    error: 25
    hint: 0
    info: 7
    warn: 41
  slug: workday-recruiting-spectral-rules
scopes:
- name: Workday Recruiting Scopes
  scope_count: 2
  slug: workday-recruiting-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: developing
  composite: 48.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.26
      facet: regulatory
      mean: 18.8
      score: 47.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.6
  coverage:
    artifact_dirs: 44
    catalog_earned: 72.0
    catalog_earned_first_party: 0.0
    catalog_gap: 43.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 48.9
    contract_governance: 45.5
    contract_quality: 33.7
    developer_ergonomics: 47.1
    discoverability: 73.2
    operational_transparency: 35.7
  previous_composite: 48.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 12
      marker_coverage: 92.3
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 47.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/workday-recruiting/workday-recruiting-2026-06-20T201608.png
security:
- kind: authentication
  name: Workday Recruiting Authentication
  slug: workday-recruiting-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Workday Recruiting Domain Security
  slug: workday-recruiting-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Workday Recruiting Trust Center
  slug: workday-recruiting-trust-center
  summary_line: trust center published
skill_count: 5
skills:
- name: workday-recruiting-create-assess-candidate
  slug: workday-recruiting-create-assess-candidate
  url: https://artifacts.apis.io/workday-recruiting/skills/workday-recruiting-create-assess-candidate.md
- name: workday-recruiting-create-job-requisition
  slug: workday-recruiting-create-job-requisition
  url: https://artifacts.apis.io/workday-recruiting/skills/workday-recruiting-create-job-requisition.md
- name: workday-recruiting-interview-scheduling-and-feedback
  slug: workday-recruiting-interview-scheduling-and-feedback
  url: https://artifacts.apis.io/workday-recruiting/skills/workday-recruiting-interview-scheduling-and-feedback.md
- name: workday-recruiting-post-job
  slug: workday-recruiting-post-job
  url: https://artifacts.apis.io/workday-recruiting/skills/workday-recruiting-post-job.md
- name: workday-recruiting-process-job-application
  slug: workday-recruiting-process-job-application
  url: https://artifacts.apis.io/workday-recruiting/skills/workday-recruiting-process-job-application.md
slug: workday-recruiting
solutions:
- description: End-to-end recruiting solution from sourcing through hire, unifying recruiting with the broader Workday HCM platform.
  name: Workday Talent Acquisition
- description: AI-driven candidate matching, screening, and recruiter productivity embedded in Workday Recruiting.
  name: HiredScore AI for Recruiting
- description: Native onboarding handoff that converts hires into engaged employees inside the Workday HCM system of record.
  name: Workday Onboarding
- description: Skills-driven hiring leveraging the Workday skills ontology across requisitions and candidate profiles.
  name: Workday Skills Cloud
tags:
- HCM
- Human Resources
- Recruiting
- Software-as-a-Service
- Talent Acquisition
use_cases:
- description: Sync requisitions, candidates, and applications between Workday and third-party ATS or CRM platforms.
  name: Applicant Tracking System Integration
- description: Push candidates from sourcing tools and job boards into Workday requisition pipelines.
  name: Talent Sourcing Automation
- description: Automatically distribute Workday job postings to external job boards and career site networks.
  name: Job Board Distribution
- description: Trigger and ingest background check results from screening vendors tied to candidate stages.
  name: Background Screening Workflow
- description: Integrate with calendar and scheduling tools to coordinate interviewer availability and candidate self-scheduling.
  name: Interview Coordination
- description: Connect Workday Recruiting to assessment platforms for skills, behavioral, and technical evaluations.
  name: Assessment and Skills Testing
- description: Extract recruiting data for reporting in BI tools, data warehouses, and people analytics platforms.
  name: Hiring Analytics and Reporting
- description: Trigger onboarding workflows in HRIS or onboarding platforms upon requisition fill or hire stage.
  name: Onboarding Handoff
- description: Enable third-party staffing agencies to submit candidates directly into Workday requisitions.
  name: Recruiting Agency Submissions
- description: Capture self-identification data and applicant flow logs to satisfy EEO, OFCCP, and regional reporting requirements.
  name: Compliance and EEO Reporting
- description: Connect internal career site workflows to surface roles to existing employees.
  name: Internal Mobility
- description: Power retail, hospitality, and seasonal hiring with bulk applicant import and rapid-disposition workflows.
  name: High-Volume Hiring
website: https://www.workday.com/
---
