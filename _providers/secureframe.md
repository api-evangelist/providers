---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - https://secureframe.com/pricing
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: First-party hosted (remote) Model Context Protocol server exposing the Secureframe compliance platform as 112 tools across 41 categories — 63 read, 49 write — mapped one-for-one onto the Public API op
  name: Secureframe MCP Server
  slug: mcp-server
- baseURL: https://api.secureframe.com
  baseurl_source: declared
  description: This document describes the API for reading and updating Cloud Resources.
  name: Secureframe Cloud Resource API
  phrasing_intents:
  - id: cloudResourcesIndex
    intent: List cloud resources
    question: Which cloud resources are connected to my account?
  - id: cloudResourcesShow
    intent: Get a cloud resource
    question: What are the details of one cloud resource?
  - id: cloudResourcesUpdate
    intent: Update a cloud resource
    question: Can I change the owner of a cloud resource?
  phrasing_ops: 3
  slug: secureframe-cloud-resource-api
- baseURL: https://api.secureframe.com
  baseurl_source: declared
  description: This document describes the API for reading and creating Framework Asset Scopes. A Framework Asset Scope defines the scope of an asset (e.g., a Cloud Resource) within a Framework. Framework Asset Scop
  name: Secureframe Cloud Resource Framework Asset Scope API
  phrasing_intents:
  - id: cloudResourcesCompanyFrameworkAssetScopesIndex
    intent: List framework scopes for a cloud resource
    question: Which frameworks include a given cloud resource in scope?
  - id: cloudResourcesCompanyFrameworkAssetScopesCreate
    intent: Add a framework scope to a cloud resource
    question: How do I add a framework to the scope of a cloud resource?
  phrasing_ops: 2
  slug: secureframe-cloud-resource-framework-asset-scope-api
- baseURL: https://api.secureframe.com
  baseurl_source: declared
  description: This document describes the API for reading, creating, updating, and deleting Comments.
  name: Secureframe Comment API
  phrasing_intents:
  - id: commentsIndex
    intent: List and search comments
    question: What comments have been left across my Secureframe records?
  - id: commentsCreate
    intent: Comment on an object
    question: How do I add a comment to a company risk or a policy?
  - id: commentsShow
    intent: Get one comment
    question: What does a specific comment say?
  - id: commentsUpdate
    intent: Edit a comment
    question: How do I correct a typo in a comment?
  - id: commentsDestroy
    intent: Delete a comment
    question: How do I delete a comment I posted by mistake?
  phrasing_ops: 5
  slug: secureframe-comment-api
- baseURL: https://api.secureframe.com
  baseurl_source: declared
  description: This document describes the API for reading Controls.
  name: Secureframe Control API
  phrasing_intents:
  - id: companyControlV2sIndex
    intent: List controls
    question: Which controls are enabled in my policy?
  - id: companyControlV2sShow
    intent: Get a control
    question: How do I look up one control by ID?
  phrasing_ops: 2
  slug: secureframe-control-api
- baseURL: https://api.secureframe.com
  baseurl_source: declared
  description: This document describes the API for publishing data to a custom integration.
  name: Secureframe Custom Integration API
  phrasing_intents:
  - id: customConnectionsResourceDataCreate
    intent: Publish resource data to a custom connection
    question: How do I push inventory or user data from my system into a custom integration?
  phrasing_ops: 1
  slug: secureframe-custom-integration-api
- baseURL: https://api.secureframe.com
  baseurl_source: declared
  description: This document describes the API for reading Devices.
  name: Secureframe Device API
  phrasing_intents:
  - id: devicesIndex
    intent: List and search devices
    question: Which devices in our fleet have an unencrypted hard drive?
  - id: devicesShow
    intent: Get a device
    question: What is the last check-in time of a specific device?
  phrasing_ops: 2
  slug: secureframe-device-api
- baseURL: https://api.secureframe.com
  baseurl_source: declared
  description: This document describes the API for reading and creating Framework Asset Scopes. A Framework Asset Scope defines the scope of an asset (e.g., a Device) within a Framework. Framework Asset Scopes are i
  name: Secureframe Device Framework Asset Scope API
  phrasing_intents:
  - id: devicesCompanyFrameworkAssetScopesIndex
    intent: List framework asset scopes for a device
    question: Which assets are in scope for a device under a framework?
  - id: devicesCompanyFrameworkAssetScopesCreate
    intent: Add an asset scope to a device
    question: How do I scope an asset to a framework for a device?
  phrasing_ops: 2
  slug: secureframe-device-framework-asset-scope-api
- baseURL: https://api.secureframe.com
  baseurl_source: declared
  description: This document describes the API for reading Evidence.
  name: Secureframe Evidence API
  phrasing_intents:
  - id: evidencesIndex
    intent: Search and list evidence records
    question: Can I search my evidence records with a keyword?
  - id: evidencesShow
    intent: Get one evidence record
    question: Can I fetch a single evidence record by ID?
  phrasing_ops: 2
  slug: secureframe-evidence-api
- baseURL: https://api.secureframe.com
  baseurl_source: declared
  description: This document describes the API for staging a direct-to-storage file upload.
  name: Secureframe File Upload API
  phrasing_intents:
  - id: fileUploadsCreate
    intent: Stage a file for direct-to-storage upload
    question: How do I upload a file straight to storage without sending its bytes through the API?
  phrasing_ops: 1
  slug: secureframe-file-upload-api
- baseURL: https://api.secureframe.com
  baseurl_source: declared
  description: This document describes the API for reading Frameworks.
  name: Secureframe Framework API
  phrasing_intents:
  - id: companyFrameworksIndex
    intent: List compliance frameworks
    question: Which compliance frameworks does Secureframe offer?
  - id: companyFrameworksShow
    intent: Get a compliance framework
    question: What does one framework contain?
  phrasing_ops: 2
  slug: secureframe-framework-api
- baseURL: https://api.secureframe.com
  baseurl_source: declared
  description: This document describes the API for reading Framework Requirements.
  name: Secureframe Framework Requirement API
  phrasing_intents:
  - id: companyFrameworkRequirementsIndex
    intent: List and filter framework requirements
    question: Which framework requirements are currently unhealthy or at risk?
  - id: companyFrameworkRequirementsShow
    intent: Get a framework requirement
    question: What does a single framework requirement contain?
  phrasing_ops: 2
  slug: secureframe-framework-requirement-api
- baseURL: https://api.secureframe.com
  baseurl_source: declared
  description: This document describes the API for reading and archiving Integration Connections.
  name: Secureframe Integration Connection API
  phrasing_intents:
  - id: companyVendorConnectionsIndex
    intent: List integration connections
    question: Which integration connections does my company have set up?
  - id: companyVendorConnectionsShow
    intent: Get an integration connection
    question: What is the status of one integration connection?
  - id: companyVendorConnectionsArchive
    intent: Archive an integration connection
    question: How do I archive an integration connection I no longer use?
  phrasing_ops: 3
  slug: secureframe-integration-connection-api
- baseURL: https://api.secureframe.com
  baseurl_source: declared
  description: This document describes the API for reading, creating, updating, and deleting Knowledge Base Answers.
  name: Secureframe Knowledge Base Answer API
  phrasing_intents:
  - id: knowledgeBaseAnswersShow
    intent: Get a knowledge base answer
    question: How do I read the text of a single answer in the knowledge base?
  - id: knowledgeBaseAnswersUpdate
    intent: Update a knowledge base answer
    question: How do I edit the text of an existing knowledge base answer?
  - id: knowledgeBaseAnswersDestroy
    intent: Delete a knowledge base answer
    question: How do I delete a knowledge base answer?
  - id: knowledgeBaseAnswersCreate
    intent: Add an answer to a knowledge base question
    question: How do I add a new answer to a knowledge base question?
  phrasing_ops: 4
  slug: secureframe-knowledge-base-answer-api
- baseURL: https://api.secureframe.com
  baseurl_source: declared
  description: This document describes the API for reading, creating, updating, and deleting Knowledge Base Questions.
  name: Secureframe Knowledge Base Question API
  phrasing_intents:
  - id: knowledgeBaseQuestionsShow
    intent: Get a knowledge base question
    question: Can I read the text of one FAQ entry from the knowledge base?
  - id: knowledgeBaseQuestionsUpdate
    intent: Update a knowledge base question
    question: Can I change the content of a knowledge base question?
  - id: knowledgeBaseQuestionsDestroy
    intent: Delete a knowledge base question
    question: Can I remove a knowledge base question?
  - id: knowledgeBaseQuestionsCreate
    intent: Create a knowledge base question
    question: How do I add a new FAQ to the knowledge base?
  phrasing_ops: 4
  slug: secureframe-knowledge-base-question-api
- baseURL: https://api.secureframe.com
  baseurl_source: declared
  description: This document describes the API for reading, creating, updating, and discarding POA&M (Plan of Action & Milestones) items.
  name: Secureframe POA&M Item API
  phrasing_intents:
  - id: poamItemsIndex
    intent: List and search POA&M items
    question: How do I see all the POA&M items I have in Secureframe?
  - id: poamItemsCreate
    intent: Create a POA&M item
    question: How do I add a new POA&M item for a discovered issue?
  - id: poamItemsShow
    intent: Get a POA&M item
    question: What are the due date and status of one POA&M item?
  - id: poamItemsUpdate
    intent: Update a POA&M item
    question: Can I change the due date of an existing POA&M item?
  - id: poamItemsDiscard
    intent: Discard a POA&M item
    question: How do I discard a POA&M item I no longer need?
  phrasing_ops: 5
  slug: secureframe-poa-m-item-api
- baseURL: https://api.secureframe.com
  baseurl_source: declared
  description: This document describes the API for reading Policies. Policies are returned in every status, including drafts and archived ones. Filter with `?q=status:published` to narrow. Note that `q` free-text se
  name: Secureframe Policy API
  phrasing_intents:
  - id: policiesIndex
    intent: List security policies
    question: Which security policies exist in our account?
  - id: policiesShow
    intent: Get a policy
    question: How do I read the full text of a policy?
  phrasing_ops: 2
  slug: secureframe-policy-api
- baseURL: https://api.secureframe.com
  baseurl_source: declared
  description: This document describes the API for reading and updating Repositories.
  name: Secureframe Repository API
  phrasing_intents:
  - id: repositoriesIndex
    intent: List repositories
    question: Which repositories does Secureframe track?
  - id: repositoriesShow
    intent: Get a repository
    question: What are the details of one repository?
  - id: repositoriesUpdate
    intent: Set a repository's audit scope
    question: How do I mark a repository as in or out of audit scope?
  phrasing_ops: 3
  slug: secureframe-repository-api
- baseURL: https://api.secureframe.com
  baseurl_source: declared
  description: This document describes the API for reading Framework Asset Scopes. A Framework Asset Scope defines the scope of an asset (e.g., a Repository) within a Framework. Framework Asset Scopes are immutable.
  name: Secureframe Repository Framework Asset Scope API
  phrasing_intents:
  - id: repositoriesCompanyFrameworkAssetScopesIndex
    intent: List a repository's framework asset scopes
    question: Which assets in a repository are in scope for a framework?
  - id: repositoriesCompanyFrameworkAssetScopesCreate
    intent: Add an asset scope to a repository
    question: How do I add a framework asset scope to a repository?
  phrasing_ops: 2
  slug: secureframe-repository-framework-asset-scope-api
- baseURL: https://api.secureframe.com
  baseurl_source: declared
  description: This document describes the API for reading Risks.
  name: Secureframe Risk API
  phrasing_intents:
  - id: companyRisksIndex
    intent: List and search company risks
    question: What risks are flagged against our company in Secureframe?
  - id: companyRisksShow
    intent: Get one risk
    question: How do I look up a single risk by ID?
  phrasing_ops: 2
  slug: secureframe-risk-api
- baseURL: https://api.secureframe.com
  baseurl_source: declared
  description: This document describes the API for creating Security Questionnaires.
  name: Secureframe Security Questionnaire API
  phrasing_intents:
  - id: securityQuestionnairesCreate
    intent: Create a security questionnaire
    question: How do I create a security questionnaire for a client?
  phrasing_ops: 1
  slug: secureframe-security-questionnaire-api
- baseURL: https://api.secureframe.com
  baseurl_source: declared
  description: This document describes the API for reading, creating, updating, and deleting SSP Duties.
  name: Secureframe SSP Duty API
  phrasing_intents:
  - id: companySspDutyAssignmentMatrixDutiesIndex
    intent: List SSP report duties
    question: What duties make up an SSP report assignment matrix?
  - id: companySspDutyAssignmentMatrixDutiesCreate
    intent: Add a duty to an SSP report
    question: How do I add a new duty to an SSP report?
  - id: companySspDutyAssignmentMatrixDutiesShow
    intent: Get one SSP duty
    question: What is the description of a specific SSP duty?
  - id: companySspDutyAssignmentMatrixDutiesUpdate
    intent: Update an SSP duty
    question: Can I rename an existing SSP duty?
  - id: companySspDutyAssignmentMatrixDutiesDestroy
    intent: Delete an SSP duty
    question: How do I remove a duty from an SSP report?
  phrasing_ops: 5
  slug: secureframe-ssp-duty-api
- baseURL: https://api.secureframe.com
  baseurl_source: declared
  description: This document describes the API for reading, creating, and deleting SSP Duty Roles.
  name: Secureframe SSP Duty Role API
  phrasing_intents:
  - id: companySspDutyAssignmentMatrixAssignmentsIndex
    intent: List SSP duty-to-role assignments
    question: Which roles are assigned to each SSP duty in my report?
  - id: companySspDutyAssignmentMatrixAssignmentsCreate
    intent: Assign a role to an SSP duty
    question: How do I assign a role to an SSP duty for a report?
  - id: companySspDutyAssignmentMatrixAssignmentsShow
    intent: Get one SSP duty role assignment
    question: What role is assigned to a particular SSP duty?
  - id: companySspDutyAssignmentMatrixAssignmentsDestroy
    intent: Delete an SSP duty role assignment
    question: How do I remove a role from an SSP duty?
  phrasing_ops: 4
  slug: secureframe-ssp-duty-role-api
- baseURL: https://api.secureframe.com
  baseurl_source: declared
  description: This document describes the API for reading, creating, updating, and deleting SSP Policies.
  name: Secureframe SSP Policy API
  phrasing_intents:
  - id: companySspPoliciesIndex
    intent: List and search SSP policies
    question: Which SSP policies do we have on file in Secureframe?
  - id: companySspPoliciesCreate
    intent: Create an SSP policy
    question: How do I add a new SSP policy to a report?
  - id: companySspPoliciesShow
    intent: Get an SSP policy
    question: What control and summary does a given SSP policy have?
  - id: companySspPoliciesUpdate
    intent: Update an SSP policy
    question: Can I rename an SSP policy?
  - id: companySspPoliciesDestroy
    intent: Delete an SSP policy
    question: How do I remove an SSP policy?
  phrasing_ops: 5
  slug: secureframe-ssp-policy-api
- baseURL: https://api.secureframe.com
  baseurl_source: declared
  description: This document describes the API for reading and creating SSP Reports.
  name: Secureframe SSP Report API
  phrasing_intents:
  - id: companySspReportsIndex
    intent: List SSP reports
    question: Which SSP reports on my account are ready to export?
  - id: companySspReportsCreate
    intent: Create an SSP report
    question: How do I create a new SSP report for a framework?
  - id: companySspReportsShow
    intent: Get an SSP report
    question: What is the completion progress of a specific SSP report?
  phrasing_ops: 3
  slug: secureframe-ssp-report-api
- baseURL: https://api.secureframe.com
  baseurl_source: declared
  description: This document describes the API for reading and updating SSP Report Assessment Objectives.
  name: Secureframe SSP Report Assessment Objective API
  phrasing_intents:
  - id: companySspReportAssessmentObjectivesIndex
    intent: List SSP report assessment objectives
    question: What assessment objectives are on my SSP reports?
  - id: companySspReportAssessmentObjectivesShow
    intent: Get an SSP assessment objective
    question: What is the implementation statement of one SSP objective?
  - id: companySspReportAssessmentObjectivesUpdate
    intent: Update an SSP assessment objective
    question: How do I mark an SSP objective as implemented?
  phrasing_ops: 3
  slug: secureframe-ssp-report-assessment-objective-api
- baseURL: https://api.secureframe.com
  baseurl_source: declared
  description: This document describes the API for reading and updating SSP Report Sections.
  name: Secureframe SSP Report Section API
  phrasing_intents:
  - id: companySspReportSectionsIndex
    intent: List sections of an SSP report
    question: Which sections are on my SSP report and in what order?
  - id: companySspReportSectionsShow
    intent: Get one SSP report section
    question: What status is a particular SSP report section in?
  - id: companySspReportSectionsUpdate
    intent: Update an SSP report section
    question: How do I mark an SSP report section as completed?
  phrasing_ops: 3
  slug: secureframe-ssp-report-section-api
- baseURL: https://api.secureframe.com
  baseurl_source: declared
  description: This document describes the API for reading and updating SSP Report Section Blocks.
  name: Secureframe SSP Report Section Block API
  phrasing_intents:
  - id: companySspReportSectionBlocksIndex
    intent: List SSP report section blocks
    question: Which section blocks exist across my SSP reports?
  - id: companySspReportSectionBlocksShow
    intent: Get an SSP report section block
    question: What is the value of one SSP report section block?
  - id: companySspReportSectionBlocksUpdate
    intent: Update an SSP report section block
    question: How do I change the value of an SSP report section block?
  phrasing_ops: 3
  slug: secureframe-ssp-report-section-block-api
- baseURL: https://api.secureframe.com
  baseurl_source: declared
  description: This document describes the API for reading, creating, updating, and deleting SSP Roles.
  name: Secureframe SSP Role API
  phrasing_intents:
  - id: companySspDutyAssignmentMatrixRolesIndex
    intent: List and search SSP roles
    question: Which SSP roles exist across my reports?
  - id: companySspDutyAssignmentMatrixRolesCreate
    intent: Create an SSP role
    question: How do I add a new role to an SSP report?
  - id: companySspDutyAssignmentMatrixRolesShow
    intent: Get an SSP role
    question: What does a specific SSP role cover?
  - id: companySspDutyAssignmentMatrixRolesUpdate
    intent: Update an SSP role
    question: Can I rename an SSP role?
  - id: companySspDutyAssignmentMatrixRolesDestroy
    intent: Delete an SSP role
    question: How do I remove a role from an SSP report?
  phrasing_ops: 5
  slug: secureframe-ssp-role-api
- baseURL: https://api.secureframe.com
  baseurl_source: declared
  description: This document describes the API for reading, creating, updating, and deleting SSP Vendors.
  name: Secureframe SSP Vendor API
  phrasing_intents:
  - id: companySspVendorsIndex
    intent: List and search SSP vendors
    question: Which SSP vendors have been added for my SSP reports?
  - id: companySspVendorsCreate
    intent: Add an SSP vendor
    question: How do I add a new SSP vendor to my report?
  - id: companySspVendorsShow
    intent: Get an SSP vendor
    question: What categories and purpose does a specific SSP vendor have?
  - id: companySspVendorsUpdate
    intent: Update an SSP vendor
    question: Can I change the website of an SSP vendor?
  - id: companySspVendorsDestroy
    intent: Delete an SSP vendor
    question: How do I remove an SSP vendor from my report?
  phrasing_ops: 5
  slug: secureframe-ssp-vendor-api
- baseURL: https://api.secureframe.com
  baseurl_source: declared
  description: This document describes the API for reading Tasks.
  name: Secureframe Task API
  phrasing_intents:
  - id: tasksIndex
    intent: List compliance tasks with filters
    question: What Secureframe tasks are still open for my account?
  - id: tasksShow
    intent: Get an onboarding task
    question: What does a specific onboarding task ask me to do?
  phrasing_ops: 2
  slug: secureframe-task-api
- baseURL: https://api.secureframe.com
  baseurl_source: declared
  description: This document describes the API for reading, creating, and updating Tests.
  name: Secureframe Test API
  phrasing_intents:
  - id: companyTestsIndex
    intent: List the company's tests
    question: Which tests are currently enabled for my company?
  - id: companyTestsCreate
    intent: Create an upload test
    question: How do I create a test that passes while evidence is attached?
  - id: companyTestsShow
    intent: Get a test
    question: What are the details of one test?
  - id: companyTestsUpdate
    intent: Update a test
    question: How do I disable a test with a justification?
  phrasing_ops: 4
  slug: secureframe-test-api
- baseURL: https://api.secureframe.com
  baseurl_source: declared
  description: This document describes the API for creating Evidence for a Test.
  name: Secureframe Test Evidence API
  phrasing_intents:
  - id: companyTestsEvidencesCreate
    intent: Upload evidence to a test
    question: How do I attach a file as evidence to a test?
  phrasing_ops: 1
  slug: secureframe-test-evidence-api
- baseURL: https://api.secureframe.com
  baseurl_source: declared
  description: This document describes the API for creating a Test Export for a Test.
  name: Secureframe Test Export API
  phrasing_intents:
  - id: companyTestsTestExportsCreate
    intent: Export a test's evidence
    question: How do I export the evidence from a test?
  phrasing_ops: 1
  slug: secureframe-test-export-api
- baseURL: https://api.secureframe.com
  baseurl_source: declared
  description: This document describes the API for reading a Test Export.
  name: Secureframe Test Export Reading API
  phrasing_intents:
  - id: testExportsShow
    intent: Get a test export
    question: How do I fetch the results of a specific test export?
  phrasing_ops: 1
  slug: secureframe-test-export-reading-api
- baseURL: https://api.secureframe.com
  baseurl_source: declared
  description: This document describes the API for reading and archiving Vendors for companies using the Third Party Risk Management.
  name: Secureframe Third Party Risk Management Vendor API
  phrasing_intents:
  - id: tprmVendorRiskDetailsIndex
    intent: List third-party vendors
    question: Which third-party vendors are on my vendor list?
  - id: tprmVendorRiskDetailsShow
    intent: Get a third-party vendor
    question: What details are stored for one vendor?
  - id: tprmVendorRiskDetailsArchive
    intent: Archive a third-party vendor
    question: How do I archive a vendor I no longer use?
  phrasing_ops: 3
  slug: secureframe-third-party-risk-management-vendor-api
- baseURL: https://api.secureframe.com
  baseurl_source: declared
  description: 'This document describes the API for reading and updating Trust Center Requests.\ Note: In order to access this API, you need to have paid features enabled for Trust.'
  name: Secureframe Trust Center Request API
  phrasing_intents:
  - id: trustCenterRequestsIndex
    intent: List and search Trust Center requests
    question: Which Trust Center requests are still waiting to be reviewed?
  - id: trustCenterRequestsShow
    intent: Get a trust center request
    question: What is the status of a specific trust center request?
  - id: trustCenterRequestsUpdate
    intent: Approve or reject trust center requests
    question: How do I approve a signed NDA attached to a trust center request?
  phrasing_ops: 3
  slug: secureframe-trust-center-request-api
- baseURL: https://api.secureframe.com
  baseurl_source: declared
  description: This document describes the API for reading and linking User Accounts.
  name: Secureframe User Account API
  phrasing_intents:
  - id: companyUserVendorsIndex
    intent: List user accounts
    question: Which user accounts are linked to my integrations?
  - id: companyUserVendorsShow
    intent: Get a user account
    question: What are the details of one user account?
  - id: companyUserVendorsLink
    intent: Link a user to a user account
    question: How do I link a user to a user account?
  phrasing_ops: 3
  slug: secureframe-user-account-api
- baseURL: https://api.secureframe.com
  baseurl_source: declared
  description: This document describes the API for reading and updating Users.
  name: Secureframe User API
  phrasing_intents:
  - id: companyUsersIndex
    intent: List and search company users
    question: Who are all the users in my Secureframe account?
  - id: companyUsersShow
    intent: Get a company user
    question: What details are stored for one user?
  - id: companyUsersUpdate
    intent: Update a company user
    question: How do I deactivate a user?
  phrasing_ops: 3
  slug: secureframe-user-api
- baseURL: https://api.secureframe.com
  baseurl_source: declared
  description: This document describes the API for creating Evidence for a User.
  name: Secureframe User Evidence API
  phrasing_intents:
  - id: companyUsersEvidencesCreate
    intent: Upload evidence for a user
    question: How do I upload a compliance document for a user?
  phrasing_ops: 1
  slug: secureframe-user-evidence-api
- baseURL: https://api.secureframe.com
  baseurl_source: declared
  description: This document describes the API for retrieving user security settings for the provided API key's company.
  name: Secureframe User Security Settings API
  phrasing_intents:
  - id: userSecuritySettingsIndex
    intent: Get my user security settings
    question: What security settings are applied to my user account?
  phrasing_ops: 1
  slug: secureframe-user-security-settings-api
- baseURL: https://api.secureframe.com
  baseurl_source: declared
  description: This document describes the API for reading and archiving Vendors.
  name: Secureframe Vendor API
  phrasing_intents:
  - id: companyVendorsIndex
    intent: List the company's vendors
    question: Which vendors has our company listed in its vendor registry?
  - id: companyVendorsShow
    intent: Get a vendor
    question: What details are stored for one vendor?
  - id: companyVendorsArchive
    intent: Archive a vendor
    question: How do I archive a vendor?
  phrasing_ops: 3
  slug: secureframe-vendor-api
artifact_total: 56
common:
- group: other
  href: https://artifacts.apis.io/secureframe/capabilities/secureframe-capability-edges.yml
  title: Secureframe Business Capability Map
  type: CapabilityMap
  url: capabilities/secureframe-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://secureframe.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.secureframe.com/
- group: other
  title: ''
  type: Developer
  url: https://developer.secureframe.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.secureframe.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api.secureframe.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://secureframe.com/pricing
- group: commercial
  href: https://artifacts.apis.io/secureframe/plans/secureframe-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/secureframe-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/secureframe/rate-limits/secureframe-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/secureframe-rate-limits.yml
- group: start
  title: ''
  type: Login
  url: https://app.secureframe.com/login
- group: start
  title: ''
  type: SignUp
  url: https://secureframe.com/request-demo
- group: operate
  title: ''
  type: Support
  url: https://secureframe.com/contact
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.secureframe.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.secureframe.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://secureframe.com/product-updates
- group: operate
  href: https://artifacts.apis.io/secureframe/changelog/secureframe-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/secureframe-changelog.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://secureframe.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://secureframe.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/secureframe
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/secureframe
- group: company
  title: ''
  type: Blog
  url: https://secureframe.com/blog
- group: build
  title: ''
  type: Integrations
  url: https://secureframe.com/integrations
- group: agent
  href: https://artifacts.apis.io/secureframe/mcp/secureframe-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/secureframe-mcp.yml
- group: build
  href: https://artifacts.apis.io/secureframe/mcp/secureframe-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/secureframe-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/secureframe/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/secureframe/llms/secureframe-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/secureframe-llms.txt
- group: agent
  href: https://artifacts.apis.io/secureframe/well-known/secureframe-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/secureframe-well-known.yml
- group: design
  href: https://artifacts.apis.io/secureframe/conformance/secureframe-conformance.yml
  title: ''
  type: Conformance
  url: conformance/secureframe-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.secureframe.com/
- group: auth
  href: https://artifacts.apis.io/secureframe/security/secureframe-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/secureframe-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/secureframe/security/secureframe-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/secureframe-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/secureframe/security/secureframe-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/secureframe-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/secureframe/security/secureframe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/secureframe-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/secureframe/authentication/secureframe-authentication.yml
  title: ''
  type: Authentication
  url: authentication/secureframe-authentication.yml
- group: auth
  href: https://artifacts.apis.io/secureframe/scopes/secureframe-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/secureframe-scopes.yml
- group: design
  href: https://artifacts.apis.io/secureframe/errors/secureframe-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/secureframe-problem-types.yml
- group: design
  href: https://artifacts.apis.io/secureframe/conventions/secureframe-conventions.yml
  title: ''
  type: Conventions
  url: conventions/secureframe-conventions.yml
- group: design
  href: https://artifacts.apis.io/secureframe/data-model/secureframe-data-model.yml
  title: ''
  type: DataModel
  url: data-model/secureframe-data-model.yml
- group: design
  href: https://artifacts.apis.io/secureframe/lifecycle/secureframe-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/secureframe-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/secureframe/lifecycle/secureframe-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/secureframe-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/secureframe/packages/secureframe-packages.yml
  title: ''
  type: Packages
  url: packages/secureframe-packages.yml
- group: other
  href: https://artifacts.apis.io/secureframe/overlays/secureframe-public-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/secureframe-public-api-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/secureframe/finops/secureframe-finops.yml
  title: ''
  type: FinOps
  url: finops/secureframe-finops.yml
- group: commercial
  href: https://artifacts.apis.io/secureframe/terms/secureframe-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/secureframe-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/secureframe/compliance/secureframe-compliance.yml
  title: ''
  type: Attestations
  url: compliance/secureframe-compliance.yml
- group: other
  href: https://artifacts.apis.io/secureframe/eligibility/secureframe-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/secureframe-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/secureframe/ai-preferences/secureframe-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/secureframe-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/secureframe/data-license/secureframe-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/secureframe-data-license.yml
created: '2026-05-08'
description: Secureframe automates security and privacy compliance for SOC 2, ISO 27001, HIPAA, PCI DSS, GDPR, CMMC, FedRAMP, NIST 800-171 and more. Its Public API is a 112-operation, JSON:API-shaped REST contract over the compliance record of truth — frameworks, requirements, controls, tests, evidence, policies, risks, personnel, devices, cloud resources, repositories, third-party vendors, trust center requests, and the System Security Plan and POA&M artifacts CMMC and FedRAMP assessments are conducted against. Secureframe also runs a first-party hosted MCP server that exposes all 112 operations as agent-callable tools over OAuth 2.1.
finops:
- has_sources: true
  method: derived
  name: Secureframe Finops
  primary_unit: subscription
  service_category: ''
  slug: secureframe-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/secureframe.png
layout: provider
mcp_servers:
- description: Secureframe publishes a first-party hosted (remote) MCP server that exposes its compliance platform — controls, tests, evidence, frameworks, risks, vendors, personnel, SSP and POA&M records — as 112 M
  name: Secureframe MCP Server
  slug: secureframe-mcp-server
modified: '2026-08-27'
name: Secureframe
nav: Providers
network: true
overview: 'Secureframe publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 42 APIs, including Cloud Resource API, Cloud Resource Framework Asset Scope API, Comment API, and 39 more. Tagged areas include GRC, Compliance, SOC 2, ISO 27001, and Risk Management.


  The Secureframe catalog on APIs.io includes 1 Spectral governance ruleset.


  Secureframe''s developer surface includes documentation, API reference, pricing, signup flow, support, changelog, engineering blog, and 41 more developer resources.'
plans:
- name: Secureframe Plans Pricing
  plan_count: 3
  slug: secureframe-plans-pricing
- name: Secureframe Price Estimates
  plan_count: 0
  slug: secureframe-price-estimates
random_paper: 10
rate_limits:
- limit_count: 1
  name: Secureframe Rate Limits
  slug: secureframe-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Secureframe API Rules
  rule_count: 59
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 6
  slug: secureframe-rules
scopes:
- name: Secureframe Scopes
  scope_count: 1
  slug: secureframe-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 59.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.21
      facet: regulatory
      mean: 15.1
      score: 36.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.47
  coverage:
    artifact_dirs: 37
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 31.8
    contract_quality: 52.7
    developer_ergonomics: 36.6
    discoverability: 75.0
    operational_transparency: 69.0
  previous_composite: 59.5
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 41
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/secureframe/secureframe-2026-06-20T193625.png
security:
- kind: authentication
  name: Secureframe Authentication
  slug: secureframe-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Secureframe Domain Security
  slug: secureframe-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Secureframe Vulnerability Disclosure
  slug: secureframe-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Secureframe Trust Center
  slug: secureframe-trust-center
  summary_line: SOC 2, ISO 27001, FedRAMP, GDPR
skill_count: 3
skills:
- name: secureframe-asset-framework-scoping
  slug: secureframe-asset-framework-scoping
  url: https://artifacts.apis.io/secureframe/skills/secureframe-asset-framework-scoping.md
- name: secureframe-audit-evidence-collection
  slug: secureframe-audit-evidence-collection
  url: https://artifacts.apis.io/secureframe/skills/secureframe-audit-evidence-collection.md
- name: secureframe-poam-management
  slug: secureframe-poam-management
  url: https://artifacts.apis.io/secureframe/skills/secureframe-poam-management.md
slug: secureframe
tags:
- GRC
- Compliance
- SOC 2
- ISO 27001
- Risk Management
- CMMC
- FedRAMP
- Security
- Audit
- Trust
website: https://secureframe.com/
---
