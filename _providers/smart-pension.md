---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 179
  human_in_the_loop: 0
  name: Smart Pension Agentic Access
  operation_count: 383
  slug: smart-pension-agentic-access
  summary_line: 383 operations · 179 acting
api_count: 1
apis:
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The Account-Claiming API from Smart Pension — 8 operation(s) for account-claiming.
  name: Smart Pension Account Claiming API
  phrasing_intents:
  - id: postAccountClaimingConfirmPersonalData
    intent: Confirm personal details for account claiming
    question: How do I confirm my name and address when claiming a pension account?
  - id: getAccountClaimingCurrentAttempt
    intent: Get my current claiming attempt
    question: Which claiming attempt am I on right now?
  - id: getAccountClaimingAttemptsByUuid
    intent: Get an account claiming attempt by UUID
    question: Can I look up a past claiming attempt by its ID?
  - id: getAccountClaimingPasswordValidations
    intent: Check password requirements for claiming
    question: What password rules apply when claiming a pension account?
  - id: patchAccountClaimingAttemptsByUuidAdditionalData
    intent: Update additional claiming details
    question: Can I add an email address to an existing claiming attempt?
  - id: patchAccountClaimingAttemptsByUuidEmail
    intent: Change the email on a claiming attempt
    question: How do I change the email address on my claiming attempt?
  - id: patchAccountClaimingAttemptsByUuidPassword
    intent: Set a password on a claiming attempt
    question: How do I set a password for my claiming attempt?
  - id: postAccountClaimingAttempts
    intent: Start a new account claiming attempt
    question: How do I start claiming a pension account?
  phrasing_ops: 8
  slug: smart-pension-account-claiming-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The Accounts API from Smart Pension — 1 operation(s) for accounts.
  name: Smart Pension Accounts API
  phrasing_intents:
  - id: getAccounts
    intent: List accounts for my identity
    question: Which pension accounts belong to the user I'm signed in as?
  phrasing_ops: 1
  slug: smart-pension-accounts-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The AccountSubaccountsSwitchPlans API from Smart Pension — 2 operation(s) for accountsubaccountsswitchplans.
  name: Smart Pension Account Subaccounts Switch Plans API
  phrasing_intents:
  - id: postCompaniesByCompanyIdEmployeesByEmployeeIdSubaccountSwitchPlansByIdConfirm
    intent: Confirm a subaccount switch plan
    question: How do I confirm a subaccount switch plan for an employee?
  - id: postCompaniesByCompanyIdEmployeesByEmployeeIdSubaccountSwitchPlans
    intent: Switch an employee's subaccount
    question: How do I move an employee's contributions to a different subaccount?
  phrasing_ops: 2
  slug: smart-pension-accountsubaccountsswitchplans-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The AdditionalTaxResidences API from Smart Pension — 2 operation(s) for additionaltaxresidences.
  name: Smart Pension Additional Tax Residences API
  phrasing_intents:
  - id: postCompaniesByCompanyIdEmployeesByEmployeeIdAdditionalTaxResidences
    intent: Add an additional tax residence for an employee
    question: How do I record a new country where an employee pays extra tax?
  - id: getCompaniesByCompanyIdEmployeesByEmployeeIdAdditionalTaxResidences
    intent: List an employee's additional tax residences
    question: Which countries has an employee declared as an additional tax residence?
  - id: deleteCompaniesByCompanyIdEmployeesByEmployeeIdAdditionalTaxResidencesById
    intent: Remove an additional tax residence
    question: How do I remove an additional tax residence from an employee?
  - id: putCompaniesByCompanyIdEmployeesByEmployeeIdAdditionalTaxResidencesById
    intent: Replace an additional tax residence
    question: Can I overwrite an existing additional tax residence record for an employee?
  - id: patchCompaniesByCompanyIdEmployeesByEmployeeIdAdditionalTaxResidencesById
    intent: Update an additional tax residence
    question: Can I change just the tax reference number on an additional tax residence?
  phrasing_ops: 5
  slug: smart-pension-additionaltaxresidences-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The AddMoneyForms API from Smart Pension — 2 operation(s) for addmoneyforms.
  name: Smart Pension Add Money Forms API
  phrasing_intents:
  - id: postCompaniesByCompanyIdEmployeesByEmployeeIdAddMoneyFormsByType
    intent: Create an add-money form for an employee
    question: How do I create an add-money form for an employee?
  - id: getCompaniesByCompanyIdEmployeesByEmployeeIdAddMoneyFormsByType
    intent: Get an employee's add-money form
    question: What details are on an employee's add-money form?
  - id: patchCompaniesByCompanyIdEmployeesByEmployeeIdAddMoneyFormsByTypeSubmitRasConsent
    intent: Submit RAS consent on an add-money form
    question: How do I record an employee's RAS consent on an add-money form?
  phrasing_ops: 3
  slug: smart-pension-addmoneyforms-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The Adviser API from Smart Pension — 4 operation(s) for adviser.
  name: Smart Pension Adviser API
  phrasing_intents:
  - id: postAdvisers
    intent: Register a new adviser
    question: How do I register a new adviser with Smart Pension?
  - id: getAdvisers
    intent: List advisers
    question: Which advisers are registered in the Smart Pension system?
  - id: getAdvisersByToken
    intent: Look up an adviser by referral token
    question: Can I find an adviser using their referral token?
  - id: getAdvisersById
    intent: Get an adviser
    question: How do I fetch one adviser's details?
  - id: putAdvisersById
    intent: Replace an adviser's details
    question: How do I overwrite an adviser's address or telephone?
  - id: patchAdvisersById
    intent: Update an adviser's details
    question: Can I change just an adviser's email or telephone?
  - id: postAdvisersByIdManagedEmployees
    intent: Add an employee to an adviser's managed employees
    question: How do I assign an employee to an adviser?
  phrasing_ops: 7
  slug: smart-pension-adviser-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The AdviserCompanies API from Smart Pension — 2 operation(s) for advisercompanies.
  name: Smart Pension Adviser Companies API
  phrasing_intents:
  - id: postAdviserCompanies
    intent: Create an adviser company
    question: How do I add a new adviser company to the system?
  - id: patchAdviserCompaniesAdviserByAdviserIdCompanyByCompanyId
    intent: Link an adviser to a company
    question: How do I associate an adviser with a company?
  phrasing_ops: 2
  slug: smart-pension-advisercompanies-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The AdviserExports API from Smart Pension — 1 operation(s) for adviserexports.
  name: Smart Pension Adviser Exports API
  phrasing_intents:
  - id: getAdvisersByAdviserIdExportsById
    intent: Get an adviser's export
    question: Has a particular adviser export finished?
  phrasing_ops: 1
  slug: smart-pension-adviserexports-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The AdviserInvitations API from Smart Pension — 2 operation(s) for adviserinvitations.
  name: Smart Pension Adviser Invitations API
  phrasing_intents:
  - id: postCompaniesByCompanyIdAdviserInvitationsByIdCancel
    intent: Cancel an adviser invitation
    question: How do I withdraw an invitation sent to an adviser?
  - id: postCompaniesByCompanyIdAdviserInvitations
    intent: Invite an adviser to a company
    question: How do I invite an adviser to a company?
  - id: getCompaniesByCompanyIdAdviserInvitations
    intent: List adviser invitations
    question: Which advisers have been invited to a company?
  phrasing_ops: 3
  slug: smart-pension-adviserinvitations-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The Advisers API from Smart Pension — 2 operation(s) for advisers.
  name: Smart Pension Advisers API
  phrasing_intents:
  - id: deleteCompaniesByCompanyIdAdvisersById
    intent: Remove an adviser from a company
    question: How do I take a financial adviser off a company's record?
  - id: getCompaniesByCompanyIdAdvisers
    intent: List advisers for a company
    question: Which advisers are set up for a company?
  phrasing_ops: 2
  slug: smart-pension-advisers-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The Assessments API from Smart Pension — 2 operation(s) for assessments.
  name: Smart Pension Assessments API
  phrasing_intents:
  - id: getCompaniesByCompanyIdEmployeesByEmployeeIdAssessmentsById
    intent: Get one employee pension assessment
    question: What does a specific employee's pension assessment say?
  - id: getCompaniesByCompanyIdEmployeesByEmployeeIdAssessments
    intent: List an employee's pension assessments
    question: Which pension assessments have been done for an employee?
  phrasing_ops: 2
  slug: smart-pension-assessments-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The AvailableFunds API from Smart Pension — 1 operation(s) for availablefunds.
  name: Smart Pension Available Funds API
  phrasing_intents:
  - id: getCompaniesByCompanyIdAvailableFunds
    intent: Get a company's available pension funds
    question: How much pension fund is available to a company?
  phrasing_ops: 1
  slug: smart-pension-availablefunds-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The AvailableGlidepath API from Smart Pension — 1 operation(s) for availableglidepath.
  name: Smart Pension Available Glidepath API
  phrasing_intents:
  - id: getCompaniesByCompanyIdEmployeesByEmployeeIdAvailableGlidepaths
    intent: List glidepaths an employee can choose from
    question: Which glidepaths are available to an employee at my company?
  phrasing_ops: 1
  slug: smart-pension-availableglidepath-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The AvailableWithdrawalOptions API from Smart Pension — 1 operation(s) for availablewithdrawaloptions.
  name: Smart Pension Available Withdrawal Options API
  phrasing_intents:
  - id: getCompaniesByCompanyIdEmployeesByEmployeeIdAvailableWithdrawalOptions
    intent: List withdrawal options for an employee
    question: What withdrawal options are available to an employee?
  phrasing_ops: 1
  slug: smart-pension-availablewithdrawaloptions-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The BankAccountDetail API from Smart Pension — 2 operation(s) for bankaccountdetail.
  name: Smart Pension Bank Account Detail API
  phrasing_intents:
  - id: postCompaniesByCompanyIdEmployeesByEmployeeIdBankAccountDetail
    intent: Save an employee's bank account details
    question: How do I record the bank account details for one of my employees?
  - id: getCompaniesByCompanyIdEmployeesByEmployeeIdBankAccountDetail
    intent: Get an employee's bank account detail
    question: What bank account details are on file for an employee?
  - id: putCompaniesByCompanyIdEmployeesByEmployeeIdBankAccountDetail
    intent: Replace an employee's bank account detail
    question: How do I overwrite all of an employee's bank account details at once?
  - id: patchCompaniesByCompanyIdEmployeesByEmployeeIdBankAccountDetail
    intent: Update an employee's bank account detail
    question: Can I change just the account name on an employee's bank account?
  - id: postCompaniesByCompanyIdEmployeesByEmployeeIdBankAccountDetailValidate
    intent: Validate an employee's bank account detail
    question: Can I check that an employee's bank account number is valid before saving it?
  phrasing_ops: 5
  slug: smart-pension-bankaccountdetail-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The Batch API from Smart Pension — 1 operation(s) for batch.
  name: Smart Pension Batch API
  phrasing_intents:
  - id: postBatch
    intent: Submit a batch of pension operations
    question: How do I send several pension operations in one request?
  phrasing_ops: 1
  slug: smart-pension-batch-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The Benefit API from Smart Pension — 3 operation(s) for benefit.
  name: Smart Pension Benefit API
  phrasing_intents:
  - id: postCompaniesByCompanyIdEmployeesByEmployeeIdBenefits
    intent: Add a benefit to an employee
    question: How do I add a new benefit to an employee at my company?
  - id: postCompaniesByCompanyIdEmployeesByEmployeeIdBenefitsByIdRequestBenefitChecks
    intent: Request benefit checks for an employee
    question: How do I request benefit checks for an employee?
  - id: postPartnersEmployeesByEmployeeIdTransferOut
    intent: Transfer an employee out of a partner
    question: How do I transfer an employee out of a partner account?
  phrasing_ops: 3
  slug: smart-pension-benefit-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The BenefitCategories API from Smart Pension — 2 operation(s) for benefitcategories.
  name: Smart Pension Benefit Categories API
  phrasing_intents:
  - id: getCompaniesByCompanyIdEmployeesByEmployeeIdBenefitCategoriesByBenefitRuleSetId
    intent: Get one employee's benefit category
    question: What does one employee's benefit category look like?
  - id: getCompaniesByCompanyIdEmployeesByEmployeeIdBenefitCategories
    intent: List an employee's benefit categories
    question: Which benefit categories apply to an employee?
  phrasing_ops: 2
  slug: smart-pension-benefitcategories-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The BenefitCheckResults API from Smart Pension — 2 operation(s) for benefitcheckresults.
  name: Smart Pension Benefit Check Results API
  phrasing_intents:
  - id: getCompaniesByCompanyIdEmployeesByEmployeeIdBenefitsByIdBenefitCheckResults
    intent: Get one employee's pension benefit check results
    question: What did a specific employee's pension benefit check return?
  - id: putCompaniesByCompanyIdEmployeesByEmployeeIdBenefitsByBenefitIdBenefitCheckResultsById
    intent: Replace a benefit check result
    question: How do I overwrite a benefit check result after a user finishes KYC?
  - id: patchCompaniesByCompanyIdEmployeesByEmployeeIdBenefitsByBenefitIdBenefitCheckResultsById
    intent: Update a benefit check result
    question: Can I partially update a benefit check result after KYC?
  phrasing_ops: 3
  slug: smart-pension-benefitcheckresults-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The BenefitEvidenceTypes API from Smart Pension — 1 operation(s) for benefitevidencetypes.
  name: Smart Pension Benefit Evidence Types API
  phrasing_intents:
  - id: getCompaniesByCompanyIdEmployeesByEmployeeIdBenefitFormBenefitEvidences
    intent: List an employee's benefit evidence types
    question: Which evidence types are required for an employee's benefit form?
  phrasing_ops: 1
  slug: smart-pension-benefitevidencetypes-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The BenefitForm API from Smart Pension — 9 operation(s) for benefitform.
  name: Smart Pension Benefit Form API
  phrasing_intents:
  - id: patchCompaniesByCompanyIdEmployeesByEmployeeIdBenefitFormBenefitEvidenceUploadsConfirmAll
    intent: Confirm all benefit evidence uploads
    question: How do I confirm every piece of evidence an employee uploaded for their benefit form?
  - id: postCompaniesByCompanyIdEmployeesByEmployeeIdBenefitFormBenefitEvidenceUploads
    intent: Upload evidence for a benefit form
    question: How do I upload a document as evidence for an employee's benefit form?
  - id: getCompaniesByCompanyIdEmployeesByEmployeeIdBenefitFormBenefitEvidenceUploads
    intent: List an employee's benefit evidence uploads
    question: What evidence has an employee uploaded for their benefit form?
  - id: deleteCompaniesByCompanyIdEmployeesByEmployeeIdBenefitFormBenefitEvidenceUploadsByBenefitEvidenceUploadId
    intent: Delete a benefit evidence upload
    question: How do I remove an evidence file from a benefit form?
  - id: putCompaniesByCompanyIdEmployeesByEmployeeIdBenefitFormBenefitEvidenceUploadsByBenefitEvidenceUploadId
    intent: Replace a benefit evidence upload
    question: How do I replace an existing evidence file on a benefit form?
  - id: patchCompaniesByCompanyIdEmployeesByEmployeeIdBenefitFormBenefitEvidenceUploadsByBenefitEvidenceUploadId
    intent: Upload a benefit evidence file
    question: How do I attach bank statements as evidence for an employee's benefit claim?
  - id: patchCompaniesByCompanyIdEmployeesByEmployeeIdBenefitFormBenefitQuestionResponses
    intent: Submit answers to benefit form questions
    question: How do I answer the questions on an employee's benefit form?
  - id: postCompaniesByCompanyIdEmployeesByEmployeeIdBenefitFormCancel
    intent: Cancel an employee's benefit form
    question: How do I cancel an employee's benefit form before it's submitted?
  phrasing_ops: 15
  slug: smart-pension-benefitform-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The BenefitGroupAutoAllocatorResults API from Smart Pension — 2 operation(s) for benefitgroupautoallocatorresults.
  name: Smart Pension Benefit Group Auto Allocator Results API
  phrasing_intents:
  - id: getCompaniesByCompanyIdBenefitGroupAutoAllocatorResultsById
    intent: Get one auto-allocation result
    question: What did the auto allocator decide for one allocation result?
  - id: getCompaniesByCompanyIdBenefitGroupAutoAllocatorResults
    intent: List auto-allocation results
    question: Which auto-allocated benefit groups exist for a company?
  phrasing_ops: 2
  slug: smart-pension-benefitgroupautoallocatorresults-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The BenefitGroups API from Smart Pension — 3 operation(s) for benefitgroups.
  name: Smart Pension Benefit Groups API
  phrasing_intents:
  - id: getCompaniesByCompanyIdBenefitGroupsById
    intent: Get one benefit group
    question: How do I look up a single benefit group for a company?
  - id: getCompaniesByCompanyIdBenefitGroups
    intent: List a company's benefit groups
    question: Which benefit groups does a company offer?
  - id: getCompaniesByCompanyIdEmployeesByEmployeeIdBenefitGroup
    intent: Get an employee's benefit group
    question: What benefit group is an employee enrolled in?
  phrasing_ops: 3
  slug: smart-pension-benefitgroups-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The BenefitMoneyOutState API from Smart Pension — 1 operation(s) for benefitmoneyoutstate.
  name: Smart Pension Benefit Money Out State API
  phrasing_intents:
  - id: getCompaniesByCompanyIdEmployeesByEmployeeIdBenefitMoneyOutState
    intent: Get an employee's benefit money out state
    question: Has my employee's benefit money been paid out yet?
  phrasing_ops: 1
  slug: smart-pension-benefitmoneyoutstate-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The Benefits API from Smart Pension — 2 operation(s) for benefits.
  name: Smart Pension Benefits API
  phrasing_intents:
  - id: getCompaniesByCompanyIdEmployeesByEmployeeIdBenefitsById
    intent: Get one employee benefit
    question: What does a specific employee benefit record contain?
  - id: getCompaniesByCompanyIdEmployeesByEmployeeIdBenefits
    intent: List an employee's benefits
    question: Which benefits does an employee receive?
  phrasing_ops: 2
  slug: smart-pension-benefits-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The BenefitSchedule API from Smart Pension — 1 operation(s) for benefitschedule.
  name: Smart Pension Benefit Schedule API
  phrasing_intents:
  - id: deleteCompaniesByCompanyIdEmployeesByEmployeeIdBenefitSchedule
    intent: Remove an employee's benefit schedule
    question: Can I clear an employee's benefit schedule?
  - id: getCompaniesByCompanyIdEmployeesByEmployeeIdBenefitSchedule
    intent: Get one employee's benefit schedule
    question: What benefit amount and age does a particular employee get?
  - id: putCompaniesByCompanyIdEmployeesByEmployeeIdBenefitSchedule
    intent: Set an employee's benefit schedule
    question: How do I set a fixed benefit amount and end age for an employee?
  - id: patchCompaniesByCompanyIdEmployeesByEmployeeIdBenefitSchedule
    intent: Change part of an employee's benefit schedule
    question: Can I raise just the benefit amount without touching the end age?
  phrasing_ops: 4
  slug: smart-pension-benefitschedule-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The BenefitStatements API from Smart Pension — 3 operation(s) for benefitstatements.
  name: Smart Pension Benefit Statements API
  phrasing_intents:
  - id: postCompaniesByCompanyIdBenefitStatements
    intent: Request benefit statements for employees
    question: How do I generate benefit statements for several employees at once?
  - id: postCompaniesByCompanyIdEmployeesByEmployeeIdBenefitStatements
    intent: Request a benefit statement for one employee
    question: Can I request a benefit statement for a single employee?
  - id: getCompaniesByCompanyIdEmployeesByEmployeeIdBenefitStatementsById
    intent: Get an employee's benefit statement
    question: How do I view one employee's benefit statement?
  phrasing_ops: 3
  slug: smart-pension-benefitstatements-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The Cities API from Smart Pension — 1 operation(s) for cities.
  name: Smart Pension Cities API
  phrasing_intents:
  - id: getCitiesByCountryCodeAutocomplete
    intent: Autocomplete cities by country
    question: How do I suggest cities in a country that start with a prefix?
  phrasing_ops: 1
  slug: smart-pension-cities-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The Companies API from Smart Pension — 2 operation(s) for companies.
  name: Smart Pension Companies API
  phrasing_intents:
  - id: getCompaniesBySlug
    intent: Look up a company by slug
    question: How do I find a company when I only know its slug?
  - id: postCompaniesByCompanyIdEmployeesByEmployeeIdPresignedPost
    intent: Get a presigned upload URL for an employee
    question: How do I upload a file for an employee without sending it to the company server?
  phrasing_ops: 2
  slug: smart-pension-companies-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The Company API from Smart Pension — 3 operation(s) for company.
  name: Smart Pension Company API
  phrasing_intents:
  - id: postCompanies
    intent: Create a pension scheme company
    question: How do I set up a new company for a pension scheme?
  - id: getCompanies
    intent: List pension scheme companies
    question: Which pension scheme companies are set up in Keystone?
  - id: getCompaniesByCompanyId
    intent: Get a pension scheme company
    question: What are the details of one company in a pension scheme?
  - id: putCompaniesByCompanyId
    intent: Replace a pension scheme company
    question: How do I overwrite a company's details in full?
  - id: patchCompaniesByCompanyId
    intent: Update a pension scheme company
    question: Can I change just a company's address or adviser?
  - id: getCompaniesByCompanyIdSchemes
    intent: List a company's pension schemes
    question: What pension schemes does one company have?
  phrasing_ops: 6
  slug: smart-pension-company-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The CompanyAutomations API from Smart Pension — 1 operation(s) for companyautomations.
  name: Smart Pension Company Automations API
  phrasing_intents:
  - id: getCompaniesByCompanyIdCompanyAutomation
    intent: Get a company's automation settings
    question: What automation settings does a company have?
  - id: putCompaniesByCompanyIdCompanyAutomation
    intent: Replace a company's automation settings
    question: How do I overwrite a company's automation letter and postponement period?
  - id: patchCompaniesByCompanyIdCompanyAutomation
    intent: Change a company's automation settings
    question: Can I change only the postponement period of a company's automation?
  phrasing_ops: 3
  slug: smart-pension-companyautomations-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The CompanyBranding API from Smart Pension — 1 operation(s) for companybranding.
  name: Smart Pension Company Branding API
  phrasing_intents:
  - id: postCompaniesByCompanyIdCompanyBranding
    intent: Create a company's branding
    question: How do I set up branding for a new company?
  - id: getCompaniesByCompanyIdCompanyBranding
    intent: Get a company's branding
    question: What logo and description does a company have branded?
  - id: putCompaniesByCompanyIdCompanyBranding
    intent: Replace a company's branding
    question: How do I overwrite a company's branding details?
  - id: patchCompaniesByCompanyIdCompanyBranding
    intent: Update a company's branding
    question: Can I change just a company's logo without resending everything?
  phrasing_ops: 4
  slug: smart-pension-companybranding-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The CompanyBrandingStocks API from Smart Pension — 1 operation(s) for companybrandingstocks.
  name: Smart Pension Company Branding Stocks API
  phrasing_intents:
  - id: getCompanyBrandingStocks
    intent: List company branding stock items
    question: What company branding stock items are available?
  phrasing_ops: 1
  slug: smart-pension-companybrandingstocks-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The CompanyExports API from Smart Pension — 2 operation(s) for companyexports.
  name: Smart Pension Company Exports API
  phrasing_intents:
  - id: postCompaniesByCompanyIdExports
    intent: Export company data
    question: How do I export a company's data to a file?
  - id: getCompaniesByCompanyIdExports
    intent: List a company's exports
    question: Which exports have been made for a company?
  - id: getCompaniesByCompanyIdExportsById
    intent: Get a company export
    question: Has a particular company export been completed?
  phrasing_ops: 3
  slug: smart-pension-companyexports-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The CompanyFees API from Smart Pension — 2 operation(s) for companyfees.
  name: Smart Pension Company Fees API
  phrasing_intents:
  - id: getCompaniesByCompanyIdCompanyFeesByCompanyFeeIdInvoice
    intent: Get a company fee's invoice
    question: Where can I download the invoice for a company fee?
  - id: getCompaniesByCompanyIdCompanyFees
    intent: List a company's fees
    question: What fees does a company have?
  phrasing_ops: 2
  slug: smart-pension-companyfees-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The CompanyLookups API from Smart Pension — 1 operation(s) for companylookups.
  name: Smart Pension Company Lookups API
  phrasing_intents:
  - id: getCompanyLookups
    intent: Look up a company by name and country
    question: Can I find a company's details by its name and country?
  phrasing_ops: 1
  slug: smart-pension-companylookups-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The CompanyRules API from Smart Pension — 1 operation(s) for companyrules.
  name: Smart Pension Company Rules API
  phrasing_intents:
  - id: getCompaniesByCompanyIdCompanyRules
    intent: Get a company's company rules
    question: What company rules apply to a given company?
  phrasing_ops: 1
  slug: smart-pension-companyrules-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The CompanySchemeDetails API from Smart Pension — 1 operation(s) for companyschemedetails.
  name: Smart Pension Company Scheme Details API
  phrasing_intents:
  - id: putCompaniesByCompanyIdSchemeDetailsById
    intent: Update a company scheme detail
    question: How do I change the start date of a company's scheme detail?
  phrasing_ops: 1
  slug: smart-pension-companyschemedetails-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The Constants API from Smart Pension — 1 operation(s) for constants.
  name: Smart Pension Constants API
  phrasing_intents:
  - id: getConstants
    intent: Get the constants used by the platform
    question: What constants does the smart-pension platform use?
  phrasing_ops: 1
  slug: smart-pension-constants-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The Contribution API from Smart Pension — 1 operation(s) for contribution.
  name: Smart Pension Contribution API
  phrasing_intents:
  - id: getCompaniesByCompanyIdContributions
    intent: List a company's contributions
    question: How do I see the pension contributions made by a company?
  phrasing_ops: 1
  slug: smart-pension-contribution-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The Contributions API from Smart Pension — 2 operation(s) for contributions.
  name: Smart Pension Contributions API
  phrasing_intents:
  - id: postCompaniesByCompanyIdEmployeesByEmployeeIdContributions
    intent: Record a pension contribution
    question: How do I record a company's pension contribution for an employee?
  - id: getCompaniesByCompanyIdEmployeesByEmployeeIdContributions
    intent: List an employee's pension contributions
    question: What has been paid into a company employee's pension over time?
  - id: deleteCompaniesByCompanyIdEmployeesByEmployeeIdContributionsById
    intent: Delete a pension contribution
    question: How do I remove a pension contribution record?
  - id: getCompaniesByCompanyIdEmployeesByEmployeeIdContributionsById
    intent: Get one pension contribution
    question: What are the details of a single pension contribution?
  - id: putCompaniesByCompanyIdEmployeesByEmployeeIdContributionsById
    intent: Replace a contribution record
    question: How do I overwrite a pension contribution record for an employee?
  - id: patchCompaniesByCompanyIdEmployeesByEmployeeIdContributionsById
    intent: Update a contribution record
    question: Can I correct a single field on an employee's pension contribution?
  phrasing_ops: 6
  slug: smart-pension-contributions-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The Countries API from Smart Pension — 1 operation(s) for countries.
  name: Smart Pension Countries API
  phrasing_intents:
  - id: getCountries
    intent: List countries
    question: Which countries are available for pension plans?
  phrasing_ops: 1
  slug: smart-pension-countries-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The Currency API from Smart Pension — 1 operation(s) for currency.
  name: Smart Pension Currency API
  phrasing_intents:
  - id: getCurrencies
    intent: List supported currencies
    question: Which currencies can I use for transactions?
  phrasing_ops: 1
  slug: smart-pension-currency-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The CustomAppStyling API from Smart Pension — 1 operation(s) for customappstyling.
  name: Smart Pension Custom App Styling API
  phrasing_intents:
  - id: getCompaniesByCompanyIdStyle
    intent: Get a company's custom app styling
    question: What custom styling is applied to a company's app?
  phrasing_ops: 1
  slug: smart-pension-customappstyling-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The Customer API from Smart Pension — 4 operation(s) for customer.
  name: Smart Pension Customer API
  phrasing_intents:
  - id: postCompaniesByCompanyIdCustomers
    intent: Add a customer to a company
    question: How do I add a new employee to a company's pension scheme?
  - id: getCompaniesByCompanyIdCustomers
    intent: List a company's customers
    question: Which employees have enrolled with a pension provider?
  - id: deleteCompaniesByCompanyIdCustomersById
    intent: Delete a company customer
    question: How do I remove an employee from a company's pension scheme?
  - id: getCompaniesByCompanyIdCustomersById
    intent: Get a company customer
    question: What are the details of one customer in a company?
  - id: putCompaniesByCompanyIdCustomersById
    intent: Replace a company customer
    question: How do I overwrite a customer's record entirely?
  - id: patchCompaniesByCompanyIdCustomersById
    intent: Update a company customer
    question: How do I change a customer's telephone number?
  - id: postCompaniesByCompanyIdEnvelopeRemind
    intent: Remind a company about its pension envelope
    question: How do I send a reminder about a company's pension envelope?
  - id: getCustomersSession
    intent: Get the current customer session
    question: What customer session is my browser logged in as?
  phrasing_ops: 8
  slug: smart-pension-customer-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The CustomerLead API from Smart Pension — 3 operation(s) for customerlead.
  name: Smart Pension Customer Lead API
  phrasing_intents:
  - id: postCustomerLeads
    intent: Submit a company lead for a pension plan
    question: How do I submit a company's lead for a pension plan?
  - id: getCustomerLeadsEarliestPlanEffectiveDate
    intent: Find the earliest plan effective date
    question: When is the earliest a plan can become effective?
  - id: getCustomerLeadsByCustomerLeadId
    intent: Get a company lead
    question: How do I look up a company lead by its ID?
  phrasing_ops: 3
  slug: smart-pension-customerlead-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The DeclarationOfComplianceEmployeeTotals API from Smart Pension — 1 operation(s) for declarationofcomplianceemployeetotals.
  name: Smart Pension Declaration Of Compliance Employee Totals API
  phrasing_intents:
  - id: getCompaniesByCompanyIdDeclarationOfComplianceEmployeeTotals
    intent: Get employee totals for a declaration of compliance
    question: What are the employee totals for a declaration of compliance at a company?
  phrasing_ops: 1
  slug: smart-pension-declarationofcomplianceemployeetotals-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The DiscountedValuation API from Smart Pension — 1 operation(s) for discountedvaluation.
  name: Smart Pension Discounted Valuation API
  phrasing_intents:
  - id: getCompaniesByCompanyIdEmployeesByEmployeeIdDiscountedValuation
    intent: Get an employee's discounted valuation
    question: What is the discounted valuation for one employee at a company?
  phrasing_ops: 1
  slug: smart-pension-discountedvaluation-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The Discovery API from Smart Pension — 1 operation(s) for discovery.
  name: Smart Pension Discovery API
  phrasing_intents:
  - id: getRoot
    intent: List the API root
    question: What does the root of the smart-pension API return?
  phrasing_ops: 1
  slug: smart-pension-discovery-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The Documents API from Smart Pension — 1 operation(s) for documents.
  name: Smart Pension Documents API
  phrasing_intents:
  - id: getCompaniesByCompanyIdDocuments
    intent: List a company's documents
    question: What documents are on file for a company?
  phrasing_ops: 1
  slug: smart-pension-documents-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The EconomicZone API from Smart Pension — 1 operation(s) for economiczone.
  name: Smart Pension Economic Zone API
  phrasing_intents:
  - id: getEconomicZones
    intent: List economic zones
    question: Which economic zones are available for pension plans?
  phrasing_ops: 1
  slug: smart-pension-economiczone-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The Employee API from Smart Pension — 10 operation(s) for employee.
  name: Smart Pension Employee API
  phrasing_intents:
  - id: getCompaniesByCompanyIdEmployeesByEmployeeIdActivePayrollConfiguration
    intent: Get an employee's active payroll configuration
    question: What is the active payroll configuration for a specific employee?
  - id: postCompaniesByCompanyIdEmployees
    intent: Add an employee
    question: How do I add a new employee to a company?
  - id: getCompaniesByCompanyIdEmployees
    intent: List employees with historical data
    question: Can I list employees including those who left more than six weeks ago?
  - id: deleteCompaniesByCompanyIdEmployeesById
    intent: Remove an employee
    question: How do I remove an employee from a company?
  - id: getCompaniesByCompanyIdEmployeesById
    intent: Get an employee
    question: Can I look up one employee's details by ID?
  - id: putCompaniesByCompanyIdEmployeesById
    intent: Replace an employee record
    question: How do I overwrite an employee's record with a full set of new values?
  - id: patchCompaniesByCompanyIdEmployeesById
    intent: Update an employee's details
    question: Can I change just an employee's phone number or email?
  - id: patchCompaniesByCompanyIdEmployeesByIdMovedToEuCompany
    intent: Mark an employee as moved to an EU company
    question: How do I record that an employee moved to a company in the EU?
  phrasing_ops: 17
  slug: smart-pension-employee-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The EmployeeConfiguration API from Smart Pension — 1 operation(s) for employeeconfiguration.
  name: Smart Pension Employee Configuration API
  phrasing_intents:
  - id: putCompaniesByCompanyIdEmployeesByEmployeeIdEmployeeConfigurations
    intent: Replace an employee's pension configuration
    question: How do I set an employee's preferred currency and locale for pension contributions?
  - id: patchCompaniesByCompanyIdEmployeesByEmployeeIdEmployeeConfigurations
    intent: Update an employee's pension configuration
    question: Can I change just one field of an employee's pension configuration?
  phrasing_ops: 2
  slug: smart-pension-employeeconfiguration-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The EmployeeExternalPensions API from Smart Pension — 2 operation(s) for employeeexternalpensions.
  name: Smart Pension Employee External Pensions API
  phrasing_intents:
  - id: postCompaniesByCompanyIdEmployeesByEmployeeIdEmployeeExternalPensionsBulkUpdate
    intent: Update an employee's external pensions
    question: How do I update several external pension schemes for an employee at once?
  - id: getCompaniesByCompanyIdEmployeesByEmployeeIdEmployeeExternalPensions
    intent: List an employee's external pensions
    question: What external pension schemes has an employee enrolled in?
  phrasing_ops: 2
  slug: smart-pension-employeeexternalpensions-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The EmployeeFundHoldings API from Smart Pension — 3 operation(s) for employeefundholdings.
  name: Smart Pension Employee Fund Holdings API
  phrasing_intents:
  - id: getCompaniesByCompanyIdEmployeesByEmployeeIdEmployeeFundHoldingsById
    intent: Get one employee's fund holdings
    question: What is a specific employee's fund holding at a company?
  - id: getCompaniesByCompanyIdEmployeesByEmployeeIdEmployeeFundHoldings
    intent: Get one employee's fund holdings
    question: What funds does a particular employee hold across the company?
  - id: getCompaniesByCompanyIdEmployeesByEmployeeIdEmployeeFundsValuations
    intent: Get an employee's fund valuations
    question: What are the current values of an employee's funds?
  phrasing_ops: 3
  slug: smart-pension-employeefundholdings-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The EmployeeRateRecommendation API from Smart Pension — 1 operation(s) for employeeraterecommendation.
  name: Smart Pension Employee Rate Recommendation API
  phrasing_intents:
  - id: postCompaniesByCompanyIdEmployeesByIdEmployeeRateRecommendation
    intent: Recommend an employee's pension contribution rate
    question: What employee pension contribution rate would achieve a target retirement income?
  phrasing_ops: 1
  slug: smart-pension-employeeraterecommendation-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The EmployeeVerificationChecks API from Smart Pension — 3 operation(s) for employeeverificationchecks.
  name: Smart Pension Employee Verification Checks API
  phrasing_intents:
  - id: postCompaniesByCompanyIdEmployeesByEmployeeIdVerificationChecksGenerateVerificationUrl
    intent: Generate a verification link for an employee
    question: How do I send an employee a link to verify their identity?
  - id: getCompaniesByCompanyIdEmployeesByEmployeeIdVerificationChecksState
    intent: Check an employee's verification state
    question: Has an employee completed their verification checks?
  - id: getCompaniesByCompanyIdEmployeesByEmployeeIdVerificationChecksVerificationUrl
    intent: Get an employee's verification URL
    question: Where can an employee find their verification link?
  phrasing_ops: 3
  slug: smart-pension-employeeverificationchecks-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The EmploymentCategory API from Smart Pension — 1 operation(s) for employmentcategory.
  name: Smart Pension Employment Category API
  phrasing_intents:
  - id: getCompaniesByCompanyIdEmploymentCategories
    intent: List a company's employment categories
    question: What employment categories are set up for a company?
  phrasing_ops: 1
  slug: smart-pension-employmentcategory-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The EmploymentPeriods API from Smart Pension — 1 operation(s) for employmentperiods.
  name: Smart Pension Employment Periods API
  phrasing_intents:
  - id: getEmployeesEmploymentPeriods
    intent: List employment periods
    question: What employment periods have been recorded for employees?
  phrasing_ops: 1
  slug: smart-pension-employmentperiods-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The Enrolment API from Smart Pension — 2 operation(s) for enrolment.
  name: Smart Pension Enrolment API
  phrasing_intents:
  - id: postCompaniesByCompanyIdEnrolments
    intent: Record a company enrolment
    question: How do I record a new enrolment for a company?
  - id: getCompaniesByCompanyIdEnrolments
    intent: List a company's enrolments
    question: What enrolments has a company recorded?
  - id: deleteCompaniesByCompanyIdEnrolmentsById
    intent: Delete a company enrolment
    question: How do I remove an enrolment from a company?
  - id: getCompaniesByCompanyIdEnrolmentsById
    intent: Get one company enrolment
    question: What date is set on a specific enrolment?
  - id: putCompaniesByCompanyIdEnrolmentsById
    intent: Replace a company enrolment
    question: Can I overwrite an enrolment's event date?
  - id: patchCompaniesByCompanyIdEnrolmentsById
    intent: Change a company enrolment
    question: Can I change just the event date of an enrolment?
  phrasing_ops: 6
  slug: smart-pension-enrolment-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The EnrolmentEmployees API from Smart Pension — 1 operation(s) for enrolmentemployees.
  name: Smart Pension Enrolment Employees API
  phrasing_intents:
  - id: getCompaniesByCompanyIdEnrolmentsByEnrolmentIdEmployees
    intent: List employees on an enrolment
    question: Which employees are enrolled in a particular enrolment?
  phrasing_ops: 1
  slug: smart-pension-enrolmentemployees-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The Envelopes API from Smart Pension — 1 operation(s) for envelopes.
  name: Smart Pension Envelopes API
  phrasing_intents:
  - id: getCompaniesByCompanyIdEnvelope
    intent: Get a company's envelope
    question: What envelope does a company have set up?
  phrasing_ops: 1
  slug: smart-pension-envelopes-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The EnvelopeSigning API from Smart Pension — 1 operation(s) for envelopesigning.
  name: Smart Pension Envelope Signing API
  phrasing_intents:
  - id: getCompaniesByCompanyIdEnvelopeSigning
    intent: Check a company's envelope signing status
    question: Is my company's envelope signing set up?
  phrasing_ops: 1
  slug: smart-pension-envelopesigning-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The EstimateBenefitValuations API from Smart Pension — 1 operation(s) for estimatebenefitvaluations.
  name: Smart Pension Estimate Benefit Valuations API
  phrasing_intents:
  - id: getCompaniesByCompanyIdEmployeesByEmployeeIdBenefitCategoriesByBenefitCategoryIdEstimateBenefitValuations
    intent: Estimate a benefit valuation for an employee
    question: What is the projected value of a benefit category for an employee?
  phrasing_ops: 1
  slug: smart-pension-estimatebenefitvaluations-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The Exports API from Smart Pension — 1 operation(s) for exports.
  name: Smart Pension Exports API
  phrasing_intents:
  - id: postAdvisersByAdviserIdExports
    intent: Request an adviser export
    question: How do I export adviser data for a client?
  - id: getAdvisersByAdviserIdExports
    intent: List an adviser's export history
    question: Which exports has an adviser already requested?
  phrasing_ops: 2
  slug: smart-pension-exports-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The ExpressionOfWish API from Smart Pension — 1 operation(s) for expressionofwish.
  name: Smart Pension Expression Of Wish API
  phrasing_intents:
  - id: postCompaniesByCompanyIdEmployeesByEmployeeIdExpressionOfWish
    intent: Create an employee's pension wish
    question: How do I record a new employee's pension wish?
  - id: getCompaniesByCompanyIdEmployeesByEmployeeIdExpressionOfWish
    intent: Get an employee's pension wish
    question: What does an employee want their pension to do?
  - id: putCompaniesByCompanyIdEmployeesByEmployeeIdExpressionOfWish
    intent: Replace an employee's pension wish
    question: How do I overwrite an employee's entire pension wish?
  - id: patchCompaniesByCompanyIdEmployeesByEmployeeIdExpressionOfWish
    intent: Update an employee's pension wish
    question: Can I change just part of an employee's pension wish?
  phrasing_ops: 4
  slug: smart-pension-expressionofwish-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The ExternalEmployeeDataAvailability API from Smart Pension — 1 operation(s) for externalemployeedataavailability.
  name: Smart Pension External Employee Data Availability API
  phrasing_intents:
  - id: getCompaniesByCompanyIdExternalEmployeeDataAvailability
    intent: Check external employee data availability for a company
    question: Is external employee data available for a company?
  phrasing_ops: 1
  slug: smart-pension-externalemployeedataavailability-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The Funds API from Smart Pension — 1 operation(s) for funds.
  name: Smart Pension Funds API
  phrasing_intents:
  - id: getCompaniesByCompanyIdFunds
    intent: List a company's pension funds
    question: Which pension funds does a company hold?
  phrasing_ops: 1
  slug: smart-pension-funds-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The FundSplits API from Smart Pension — 1 operation(s) for fundsplits.
  name: Smart Pension Fund Splits API
  phrasing_intents:
  - id: getCompaniesByCompanyIdEmployeesByEmployeeIdFundSplits
    intent: List an employee's fund splits
    question: What share of each fund does an employee contribute?
  phrasing_ops: 1
  slug: smart-pension-fundsplits-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The Glidepaths API from Smart Pension — 1 operation(s) for glidepaths.
  name: Smart Pension Glidepaths API
  phrasing_intents:
  - id: postCompaniesByCompanyIdEmployeesByEmployeeIdGlidepaths
    intent: Create a glidepath for an employee
    question: How do I set up a glidepath for an employee?
  phrasing_ops: 1
  slug: smart-pension-glidepaths-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The Group API from Smart Pension — 2 operation(s) for group.
  name: Smart Pension Group API
  phrasing_intents:
  - id: postCompaniesByCompanyIdGroups
    intent: Create a pension contribution group
    question: How do I set up a new contribution group for employees?
  - id: getCompaniesByCompanyIdGroups
    intent: List a company's pension contribution groups
    question: Which pension contribution groups exist for a company?
  - id: deleteCompaniesByCompanyIdGroupsById
    intent: Delete a pension contribution group
    question: How do I remove a contribution group?
  - id: getCompaniesByCompanyIdGroupsById
    intent: Get a pension contribution group
    question: What are the settings of one contribution group?
  - id: putCompaniesByCompanyIdGroupsById
    intent: Replace a pension contribution group
    question: How do I overwrite a contribution group's settings?
  - id: patchCompaniesByCompanyIdGroupsById
    intent: Update a pension contribution group
    question: Can I change just the employee percentage of a group?
  phrasing_ops: 6
  slug: smart-pension-group-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The HistoricalContribution API from Smart Pension — 1 operation(s) for historicalcontribution.
  name: Smart Pension Historical Contribution API
  phrasing_intents:
  - id: getCompaniesByCompanyIdEmployeesByEmployeeIdHistoricalContributionsById
    intent: Get one historical contribution
    question: How do I look up a single historical contribution for an employee?
  phrasing_ops: 1
  slug: smart-pension-historicalcontribution-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The HistoricalContributions API from Smart Pension — 1 operation(s) for historicalcontributions.
  name: Smart Pension Historical Contributions API
  phrasing_intents:
  - id: getCompaniesByCompanyIdEmployeesByEmployeeIdHistoricalContributions
    intent: List an employee's historical pension contributions
    question: What has my employee contributed to their pension over the years?
  phrasing_ops: 1
  slug: smart-pension-historicalcontributions-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The HistoricalTransferIn API from Smart Pension — 1 operation(s) for historicaltransferin.
  name: Smart Pension Historical Transfer In API
  phrasing_intents:
  - id: getCompaniesByCompanyIdEmployeesByEmployeeIdHistoricalTransferInsById
    intent: Get a historical transfer-in
    question: How do I look up a historical transfer-in into an employee's account?
  phrasing_ops: 1
  slug: smart-pension-historicaltransferin-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The HistoricalTransferIns API from Smart Pension — 1 operation(s) for historicaltransferins.
  name: Smart Pension Historical Transfer Ins API
  phrasing_intents:
  - id: getCompaniesByCompanyIdEmployeesByEmployeeIdHistoricalTransferIns
    intent: List a member's historical transfer-in records
    question: What historical transfer-ins has a member received?
  phrasing_ops: 1
  slug: smart-pension-historicaltransferins-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The Identity API from Smart Pension — 2 operation(s) for identity.
  name: Smart Pension Identity API
  phrasing_intents:
  - id: getIdentityApiProfilesPersonalData
    intent: Get my personal profile data
    question: What personal details are stored on my profile?
  - id: patchIdentityApiProfilesPersonalData
    intent: Update my personal profile data
    question: How do I change my phone number or address?
  - id: getIdentityApiProfilesRegistrationData
    intent: Get my registration profile data
    question: What registration data is on my profile?
  phrasing_ops: 3
  slug: smart-pension-identity-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The Import API from Smart Pension — 3 operation(s) for import.
  name: Smart Pension Import API
  phrasing_intents:
  - id: postCompaniesByCompanyIdImports
    intent: Import data into a company
    question: How do I upload a file to import into a company?
  - id: getCompaniesByCompanyIdImports
    intent: List a company's data imports
    question: Which data imports have been run for a company?
  - id: getCompaniesByCompanyIdImportsById
    intent: Get one import on a company
    question: What status does a specific import on a company have?
  - id: getCompaniesByCompanyIdImportsByImportIdImportResults
    intent: List results of an import
    question: What records did an import create or fail?
  phrasing_ops: 4
  slug: smart-pension-import-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The IncomeAdequacyProjection API from Smart Pension — 1 operation(s) for incomeadequacyprojection.
  name: Smart Pension Income Adequacy Projection API
  phrasing_intents:
  - id: postCompaniesByCompanyIdEmployeesByIdIncomeAdequacyProjection
    intent: Project an employee's retirement income adequacy
    question: Will this employee's salary and pension cover their retirement needs?
  phrasing_ops: 1
  slug: smart-pension-incomeadequacyprojection-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The Individual API from Smart Pension — 1 operation(s) for individual.
  name: Smart Pension Individual API
  phrasing_intents:
  - id: putIndividualsRetirementAge
    intent: Set an individual's retirement age
    question: How do I record a member's retirement age?
  phrasing_ops: 1
  slug: smart-pension-individual-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The InvestmentsPerformance API from Smart Pension — 1 operation(s) for investmentsperformance.
  name: Smart Pension Investments Performance API
  phrasing_intents:
  - id: getCompaniesByCompanyIdEmployeesByEmployeeIdInvestmentsPerformance
    intent: Get one employee's investment performance
    question: How has one employee's pension investments performed over a period?
  phrasing_ops: 1
  slug: smart-pension-investmentsperformance-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The Jwks API from Smart Pension — 1 operation(s) for jwks.
  name: Smart Pension Jwks API
  phrasing_intents:
  - id: getWellKnownJwks
    intent: Get the JWKS for token verification
    question: Where do I get the public keys to verify ID tokens?
  phrasing_ops: 1
  slug: smart-pension-jwks-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The LaterLifeProjection API from Smart Pension — 1 operation(s) for laterlifeprojection.
  name: Smart Pension Later Life Projection API
  phrasing_intents:
  - id: getCompaniesByCompanyIdEmployeesByEmployeeIdLaterLifeProjection
    intent: Project later-life income for an employee
    question: What later-life income can an employee expect from a company's pension plan?
  phrasing_ops: 1
  slug: smart-pension-laterlifeprojection-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The LegalBankLocation API from Smart Pension — 1 operation(s) for legalbanklocation.
  name: Smart Pension Legal Bank Location API
  phrasing_intents:
  - id: getCountriesLegalBankLocation
    intent: List countries with legal bank locations
    question: Which countries have legal bank locations?
  phrasing_ops: 1
  slug: smart-pension-legalbanklocation-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The Letter API from Smart Pension — 2 operation(s) for letter.
  name: Smart Pension Letter API
  phrasing_intents:
  - id: postCompaniesByCompanyIdLetters
    intent: Request a letter for employees
    question: How do I request a letter for several employees at once?
  - id: deleteCompaniesByCompanyIdLettersById
    intent: Delete a company letter
    question: How do I delete a letter a company already sent?
  phrasing_ops: 2
  slug: smart-pension-letter-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The Letters API from Smart Pension — 6 operation(s) for letters.
  name: Smart Pension Letters API
  phrasing_intents:
  - id: postCompaniesByCompanyIdEmployeesByEmployeeIdLetters
    intent: Request a letter for an employee
    question: Can I generate a letter for an individual employee at my company?
  - id: getCompaniesByCompanyIdEmployeesByEmployeeIdLetters
    intent: List a company's letters for one employee
    question: What letters has a particular employee received from their company?
  - id: getCompaniesByCompanyIdEmployeesByEmployeeIdLettersById
    intent: Get one employee letter
    question: What does one letter sent to an employee say?
  - id: putCompaniesByCompanyIdEmployeesByEmployeeIdLettersById
    intent: Replace an employee letter
    question: Can I overwrite an entire letter sent to an employee?
  - id: patchCompaniesByCompanyIdEmployeesByEmployeeIdLettersById
    intent: Update an employee letter
    question: Can I change just the subject of a letter sent to an employee?
  - id: getCompaniesByCompanyIdLetters
    intent: List a company's letters
    question: What letters has a company sent overall?
  - id: getCompaniesByCompanyIdLettersById
    intent: Get a company letter
    question: What does one letter a company sent say?
  - id: postCompaniesByCompanyIdLettersPostponement
    intent: Postpone a company's letters
    question: How do I delay sending a company's letters?
  phrasing_ops: 9
  slug: smart-pension-letters-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The MandateChargeSchedule API from Smart Pension — 1 operation(s) for mandatechargeschedule.
  name: Smart Pension Mandate Charge Schedule API
  phrasing_intents:
  - id: postCompaniesByCompanyIdMandateChargeSchedule
    intent: Set a company's mandate charge day
    question: How do I set the day of the month a company is charged by direct debit?
  - id: getCompaniesByCompanyIdMandateChargeSchedule
    intent: Get a company's mandate charge schedule
    question: When does a company's direct debit charge happen each month?
  - id: patchCompaniesByCompanyIdMandateChargeSchedule
    intent: Change a company's mandate charge day
    question: Can I move a company's direct debit to a different day of the month?
  phrasing_ops: 3
  slug: smart-pension-mandatechargeschedule-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The Mandates API from Smart Pension — 4 operation(s) for mandates.
  name: Smart Pension Mandates API
  phrasing_intents:
  - id: postPaymentsServiceCompaniesByCompanyUuidMandatesByMandateUuidComplete
    intent: Mark a direct debit mandate as complete
    question: How do I mark a direct debit mandate as complete?
  - id: postPaymentsServiceCompaniesByCompanyUuidMandates
    intent: Create a direct debit mandate
    question: How do I set up a new direct debit mandate for a company?
  - id: getPaymentsServiceCompaniesByCompanyUuidMandates
    intent: List a company's direct debit mandates
    question: Which direct debit mandates does a company have?
  - id: deletePaymentsServiceCompaniesByCompanyUuidMandatesByMandateUuid
    intent: Delete a direct debit mandate
    question: How do I delete a direct debit mandate?
  - id: getPaymentsServiceCompaniesByCompanyUuidMandatesByMandateUuid
    intent: Get a direct debit mandate
    question: What are the details of one direct debit mandate?
  - id: postPaymentsServiceCompaniesByCompanyUuidMandatesByMandateUuidSelect
    intent: Select a direct debit mandate for a company
    question: How do I choose a direct debit mandate for a company?
  phrasing_ops: 6
  slug: smart-pension-mandates-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The MarketingPreference API from Smart Pension — 2 operation(s) for marketingpreference.
  name: Smart Pension Marketing Preference API
  phrasing_intents:
  - id: putEmployeesMarketingPreference
    intent: Set an employee's marketing preference
    question: How do I record an employee's marketing consent for emails?
  - id: patchEmployeesMarketingPreference
    intent: Update an employee's marketing preference
    question: Can I change an existing employee marketing preference without resending the whole record?
  - id: putUsersMarketingPreference
    intent: Set an adviser's marketing preference
    question: How do I record a financial adviser's marketing consent?
  - id: patchUsersMarketingPreference
    intent: Update a user's marketing preference
    question: Can I record a user's GDPR marketing consent for email and SMS?
  phrasing_ops: 4
  slug: smart-pension-marketingpreference-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The MembershipFees API from Smart Pension — 1 operation(s) for membershipfees.
  name: Smart Pension Membership Fees API
  phrasing_intents:
  - id: getCompaniesByCompanyIdMembershipFees
    intent: Get a company's membership fees
    question: What membership fees does a company have to pay?
  phrasing_ops: 1
  slug: smart-pension-membershipfees-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The MobileAppVersions API from Smart Pension — 1 operation(s) for mobileappversions.
  name: Smart Pension Mobile App Versions API
  phrasing_intents:
  - id: getMobileAppVersionsByMobilePlatform
    intent: Get the latest mobile app version for a platform
    question: What is the latest version of the mobile app for iOS?
  phrasing_ops: 1
  slug: smart-pension-mobileappversions-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The ModellerProjections API from Smart Pension — 1 operation(s) for modellerprojections.
  name: Smart Pension Modeller Projections API
  phrasing_intents:
  - id: postPensionForecastModellerProjection
    intent: Model a pension forecast
    question: Can I project how much a client will get in retirement based on their birth date and gender?
  phrasing_ops: 1
  slug: smart-pension-modellerprojections-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The MoneySummary API from Smart Pension — 1 operation(s) for moneysummary.
  name: Smart Pension Money Summary API
  phrasing_intents:
  - id: getCompaniesByCompanyIdEmployeesByEmployeeIdMoneySummary
    intent: Get an employee's money summary
    question: What is the money summary for one employee at a company?
  phrasing_ops: 1
  slug: smart-pension-moneysummary-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The Nationalities API from Smart Pension — 1 operation(s) for nationalities.
  name: Smart Pension Nationalities API
  phrasing_intents:
  - id: getCountriesNationality
    intent: List country nationalities
    question: Which nationalities are available for a country?
  phrasing_ops: 1
  slug: smart-pension-nationalities-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The NextPayPeriodDate API from Smart Pension — 1 operation(s) for nextpayperioddate.
  name: Smart Pension Next Pay Period Date API
  phrasing_intents:
  - id: getCompaniesByCompanyIdNextPayPeriodDates
    intent: Get a company's next pay period dates
    question: When does a company's next pay period start?
  phrasing_ops: 1
  slug: smart-pension-nextpayperioddate-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The Notifications API from Smart Pension — 2 operation(s) for notifications.
  name: Smart Pension Notifications API
  phrasing_intents:
  - id: postCompaniesByCompanyIdNotifications
    intent: Send a notification to a company
    question: How do I send an email notification to a company?
  - id: getCompaniesByCompanyIdNotifications
    intent: List a company's notifications
    question: What notifications has a company received?
  - id: deleteCompaniesByCompanyIdNotificationsById
    intent: Delete a company notification
    question: How do I remove a notification from a company?
  phrasing_ops: 3
  slug: smart-pension-notifications-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The NotificationsAccounts API from Smart Pension — 1 operation(s) for notificationsaccounts.
  name: Smart Pension Notifications Accounts API
  phrasing_intents:
  - id: postNotificationsAccounts
    intent: Create a notifications account
    question: How do I set up a new account for receiving notifications?
  phrasing_ops: 1
  slug: smart-pension-notificationsaccounts-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The Onboarding API from Smart Pension — 4 operation(s) for onboarding.
  name: Smart Pension Onboarding API
  phrasing_intents:
  - id: postOnboardingAcceptTerms
    intent: Accept onboarding terms
    question: How do I accept the terms to start onboarding?
  - id: getOnboardingStatus
    intent: Check onboarding progress
    question: Where am I in the onboarding process?
  - id: getOnboardingOptions
    intent: Get onboarding form options
    question: What fields are required for onboarding?
  - id: getOnboardingPersonalData
    intent: Get my onboarding personal data
    question: What personal details have I already entered for onboarding?
  - id: patchOnboardingPersonalData
    intent: Update onboarding personal data
    question: How do I correct my birth date on the pension form?
  phrasing_ops: 5
  slug: smart-pension-onboarding-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The OptInRequest API from Smart Pension — 2 operation(s) for optinrequest.
  name: Smart Pension Opt In Request API
  phrasing_intents:
  - id: putCompaniesByCompanyIdEmployeesByEmployeeIdOptInRequestsById
    intent: Approve an employee's pension opt-in request
    question: How do I approve an employee's pension opt-in request?
  - id: patchCompaniesByCompanyIdEmployeesByEmployeeIdOptInRequestsById
    intent: Update an employee's opt-in request approval
    question: Can I partially update an employee's pension opt-in request, such as changing its approval flag?
  - id: getCompaniesByCompanyIdOptInRequests
    intent: List a company's pension opt-in requests
    question: Which employees have submitted pension opt-in requests at my company?
  phrasing_ops: 3
  slug: smart-pension-optinrequest-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The OverfundingThresholds API from Smart Pension — 1 operation(s) for overfundingthresholds.
  name: Smart Pension Overfunding Thresholds API
  phrasing_intents:
  - id: getCompaniesByCompanyIdEmployeesByEmployeeIdOverfundingThreshold
    intent: Get an employee's overfunding threshold
    question: What is a specific employee's overfunding threshold?
  phrasing_ops: 1
  slug: smart-pension-overfundingthresholds-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The PageVisit API from Smart Pension — 1 operation(s) for pagevisit.
  name: Smart Pension Page Visit API
  phrasing_intents:
  - id: postCompaniesByCompanyIdEmployeesByEmployeeIdPageVisits
    intent: Record a page visit for an employee
    question: How do I log a page visit for one employee?
  phrasing_ops: 1
  slug: smart-pension-pagevisit-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The PaidInAmounts API from Smart Pension — 1 operation(s) for paidinamounts.
  name: Smart Pension Paid In Amounts API
  phrasing_intents:
  - id: getCompaniesByCompanyIdEmployeesByEmployeeIdPaidInAmounts
    intent: List paid-in amounts for an employee
    question: How much has an employee paid into their pension over time?
  phrasing_ops: 1
  slug: smart-pension-paidinamounts-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The Password API from Smart Pension — 2 operation(s) for password.
  name: Smart Pension Password API
  phrasing_intents:
  - id: postCustomersPassword
    intent: Set a customer's password
    question: How does a customer set a new password after a reset link?
  - id: postUsersPassword
    intent: Set a user's password
    question: How do I change a user's password with a reset token?
  phrasing_ops: 2
  slug: smart-pension-password-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The Payment API from Smart Pension — 2 operation(s) for payment.
  name: Smart Pension Payment API
  phrasing_intents:
  - id: getCompaniesByCompanyIdPaymentsById
    intent: Get one payment for a company
    question: How do I look up a single payment made by a company?
  - id: getCompaniesByCompanyIdPayments
    intent: List a company's payments
    question: Which payments has a company made?
  phrasing_ops: 2
  slug: smart-pension-payment-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The PaymentApprovals API from Smart Pension — 2 operation(s) for paymentapprovals.
  name: Smart Pension Payment Approvals API
  phrasing_intents:
  - id: postCompaniesByCompanyIdPaymentApprovals
    intent: Approve a company's payments
    question: How do I approve a company's payments so they can be processed?
  - id: getCompaniesByCompanyIdPaymentApprovalsPermitted
    intent: List payment approvals a company is allowed to use
    question: Which payment approvals is a company permitted to use?
  phrasing_ops: 2
  slug: smart-pension-paymentapprovals-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The Payroll configuration details API from Smart Pension — 1 operation(s) for payroll configuration details.
  name: Smart Pension Payroll configuration details API
  phrasing_intents:
  - id: postCompaniesByCompanyIdPayrollConfigurationsByPayrollIdPreviewPayrollConfigurationDetails
    intent: Preview a payroll configuration
    question: Can I preview how a new payroll configuration will look before saving it?
  phrasing_ops: 1
  slug: smart-pension-payroll-configuration-details-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The Payroll configurations API from Smart Pension — 2 operation(s) for payroll configurations.
  name: Smart Pension Payroll configurations API
  phrasing_intents:
  - id: postCompaniesByCompanyIdPayrollConfigurations
    intent: Create a payroll configuration
    question: How do I set up a new payroll schedule for a company?
  - id: putCompaniesByCompanyIdPayrollConfigurationsByPayrollConfigurationId
    intent: Replace a payroll configuration
    question: How do I overwrite a payroll configuration with new values?
  - id: patchCompaniesByCompanyIdPayrollConfigurationsByPayrollConfigurationId
    intent: Update a payroll configuration
    question: Can I change just the frequency of an existing payroll configuration?
  phrasing_ops: 3
  slug: smart-pension-payroll-configurations-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The PayrollConfiguration API from Smart Pension — 2 operation(s) for payrollconfiguration.
  name: Smart Pension Payroll Configuration API
  phrasing_intents:
  - id: getCompaniesByCompanyIdPayrollConfigurations
    intent: List a company's payroll configurations
    question: Which payroll configurations are set up for a company?
  - id: deleteCompaniesByCompanyIdPayrollConfigurationsByPayrollConfigurationId
    intent: Delete a payroll configuration
    question: How do I remove a payroll configuration?
  - id: getCompaniesByCompanyIdPayrollConfigurationsByPayrollConfigurationId
    intent: Get one payroll configuration
    question: How do I view a single payroll configuration?
  phrasing_ops: 3
  slug: smart-pension-payrollconfiguration-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The PayrollConfigurationDetail API from Smart Pension — 3 operation(s) for payrollconfigurationdetail.
  name: Smart Pension Payroll Configuration Detail API
  phrasing_intents:
  - id: postCompaniesByCompanyIdPayrollConfigurationsByPayrollConfigurationIdPayrollConfigurationDetailsBatchCreate
    intent: Create payroll configuration details in bulk
    question: How do I load several payroll configuration details into a payroll configuration at once?
  - id: getCompaniesByCompanyIdPayrollConfigurationsByPayrollConfigurationIdPayrollConfigurationDetailsById
    intent: Get one payroll configuration detail
    question: What cutoff date and payday does a single payroll configuration detail have?
  - id: putCompaniesByCompanyIdPayrollConfigurationsByPayrollConfigurationIdPayrollConfigurationDetailsById
    intent: Replace a payroll configuration detail
    question: How do I overwrite a payroll configuration detail with a new cutoff date and payday?
  - id: patchCompaniesByCompanyIdPayrollConfigurationsByPayrollConfigurationIdPayrollConfigurationDetailsById
    intent: Change a payroll configuration detail
    question: Can I change just the cutoff date of a payroll configuration detail?
  - id: getCompaniesByCompanyIdPayrollConfigurationsByPayrollConfigurationIdPayrollConfigurationDetails
    intent: List payroll configuration details
    question: Which pay periods are set up for a company's payroll configuration?
  phrasing_ops: 5
  slug: smart-pension-payrollconfigurationdetail-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The PensionForecast API from Smart Pension — 1 operation(s) for pensionforecast.
  name: Smart Pension Forecast API
  phrasing_intents:
  - id: postCompaniesByCompanyIdEmployeesByEmployeeIdPensionForecast
    intent: Create a member's pension forecast
    question: How do I create a pension forecast for a company member?
  - id: getCompaniesByCompanyIdEmployeesByEmployeeIdPensionForecast
    intent: Get a member's pension forecast
    question: What will a company member get in retirement at a given age?
  phrasing_ops: 2
  slug: smart-pension-pensionforecast-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The PensionForecastInputs API from Smart Pension — 1 operation(s) for pensionforecastinputs.
  name: Smart Pension Forecast Inputs API
  phrasing_intents:
  - id: getCompaniesByCompanyIdEmployeesByIdPensionForecastInputs
    intent: Get a member's pension forecast inputs
    question: What pension forecast inputs are set up for a member?
  phrasing_ops: 1
  slug: smart-pension-pensionforecastinputs-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The PensionlabConsent API from Smart Pension — 1 operation(s) for pensionlabconsent.
  name: Smart Pension Pensionlab Consent API
  phrasing_intents:
  - id: getCompaniesByCompanyIdEmployeesByEmployeeIdPensionlabConsent
    intent: Get an employee's PensionLab consent
    question: Has a particular employee given consent to use PensionLab?
  phrasing_ops: 1
  slug: smart-pension-pensionlabconsent-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The Portfolios API from Smart Pension — 2 operation(s) for portfolios.
  name: Smart Pension Portfolios API
  phrasing_intents:
  - id: postCompaniesByCompanyIdEmployeesByEmployeeIdPortfolios
    intent: Create an employee portfolio
    question: How do I create a new portfolio for an employee?
  - id: getCompaniesByCompanyIdEmployeesByEmployeeIdPortfolios
    intent: List an employee's portfolios
    question: What investment portfolios does one employee have?
  - id: getCompaniesByCompanyIdEmployeesByEmployeeIdPortfoliosById
    intent: Get one employee portfolio
    question: What are the details of a specific employee portfolio?
  phrasing_ops: 3
  slug: smart-pension-portfolios-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The Postponement API from Smart Pension — 3 operation(s) for postponement.
  name: Smart Pension Postponement API
  phrasing_intents:
  - id: postCompaniesByCompanyIdEmployeesByEmployeeIdPostponements
    intent: Request a deferral postponement for a member
    question: How do I defer a member's pension payments for a set period?
  - id: getCompaniesByCompanyIdEmployeesByEmployeeIdPostponements
    intent: List a member's deferral postponements
    question: What deferrals has a particular member been given?
  - id: deleteCompaniesByCompanyIdEmployeesByEmployeeIdPostponementsById
    intent: Cancel a member's deferral postponement
    question: Can I cancel a deferral postponement on an employee?
  - id: getCompaniesByCompanyIdEmployeesByEmployeeIdPostponementsById
    intent: Get a member's deferral postponement
    question: When does a specific deferral on an employee start and end?
  - id: putCompaniesByCompanyIdEmployeesByEmployeeIdPostponementsById
    intent: Replace a member's deferral postponement
    question: How do I fully replace a deferral postponement on an employee?
  - id: patchCompaniesByCompanyIdEmployeesByEmployeeIdPostponementsById
    intent: Change a member's deferral postponement
    question: Can I change the start date of an existing deferral postponement?
  - id: postCompaniesByCompanyIdPostponements
    intent: Request deferral postponements for several employees
    question: How do I defer pension payments for a whole group of employees at once?
  - id: getCompaniesByCompanyIdPostponements
    intent: List a company's deferral postponements
    question: Which employees have deferral postponements across the company?
  phrasing_ops: 8
  slug: smart-pension-postponement-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The PreviewContributionRates API from Smart Pension — 1 operation(s) for previewcontributionrates.
  name: Smart Pension Preview Contribution Rates API
  phrasing_intents:
  - id: getCompaniesByCompanyIdEmployeesByEmployeeIdPreviewContributionRates
    intent: Preview a member's contribution rates
    question: What pension contribution rates would apply to a member?
  phrasing_ops: 1
  slug: smart-pension-previewcontributionrates-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The Projection API from Smart Pension — 1 operation(s) for projection.
  name: Smart Pension Projection API
  phrasing_intents:
  - id: postCompaniesByCompanyIdEmployeesByEmployeeIdSubaccountsBySubaccountUuidProjections
    intent: Project a subaccount's future value
    question: How much will a subaccount be worth at a future age?
  phrasing_ops: 1
  slug: smart-pension-projection-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The Referrals API from Smart Pension — 1 operation(s) for referrals.
  name: Smart Pension Referrals API
  phrasing_intents:
  - id: postCustomersReferrals
    intent: Refer a friend to Smart Pension
    question: How do I refer a friend to Smart Pension?
  phrasing_ops: 1
  slug: smart-pension-referrals-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The RegularIncomeProjection API from Smart Pension — 1 operation(s) for regularincomeprojection.
  name: Smart Pension Regular Income Projection API
  phrasing_intents:
  - id: getCompaniesByCompanyIdEmployeesByEmployeeIdRegularIncomeProjection
    intent: Project an employee's regular income
    question: What regular income can an employee expect from a company?
  phrasing_ops: 1
  slug: smart-pension-regularincomeprojection-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The Role API from Smart Pension — 1 operation(s) for role.
  name: Smart Pension Role API
  phrasing_intents:
  - id: postCompaniesByCompanyIdCustomersByCustomerIdRole
    intent: Assign a role to a customer
    question: How do I give a customer a role within my company?
  - id: deleteCompaniesByCompanyIdCustomersByCustomerIdRole
    intent: Remove a customer's role
    question: How do I take a role away from a customer?
  - id: patchCompaniesByCompanyIdCustomersByCustomerIdRole
    intent: Update a customer's role
    question: How do I change who is an admin or signatory for a customer?
  phrasing_ops: 3
  slug: smart-pension-role-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The Scheme API from Smart Pension — 2 operation(s) for scheme.
  name: Smart Pension Scheme API
  phrasing_intents:
  - id: getSchemesAvailable
    intent: List pension schemes available to join
    question: Which pension schemes can I sign up for?
  - id: getSchemesDefault
    intent: Get the default pension scheme
    question: What is the default pension scheme?
  phrasing_ops: 2
  slug: smart-pension-scheme-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The SchemesAvailableCurrencies API from Smart Pension — 1 operation(s) for schemesavailablecurrencies.
  name: Smart Pension Schemes Available Currencies API
  phrasing_intents:
  - id: getCompaniesByCompanyIdEmployeesByEmployeeIdAvailableCurrencies
    intent: List currencies available to an employee
    question: Which pension scheme currencies can an employee choose from?
  phrasing_ops: 1
  slug: smart-pension-schemesavailablecurrencies-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The SSIF Import API from Smart Pension — 1 operation(s) for ssif import.
  name: Smart Pension SSIF Import API
  phrasing_intents:
  - id: getSsifImportsDownloadTemplate
    intent: Download the SSIF import template
    question: Where do I get the template for an SSIF import file?
  phrasing_ops: 1
  slug: smart-pension-ssif-import-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The SSIFHeadersMappings API from Smart Pension — 2 operation(s) for ssifheadersmappings.
  name: Smart Pension SSIF Headers Mappings API
  phrasing_intents:
  - id: postCompaniesByCompanyIdSsifHeadersMappings
    intent: Create an SSIF header mapping
    question: How do I map an SSIF header for a company?
  - id: getCompaniesByCompanyIdSsifHeadersMappings
    intent: List SSIF header mappings for a company
    question: Which SSIF header mappings are configured for a company?
  - id: deleteCompaniesByCompanyIdSsifHeadersMappingsById
    intent: Delete an SSIF header mapping
    question: How do I remove an SSIF mapping from a company?
  - id: getCompaniesByCompanyIdSsifHeadersMappingsById
    intent: Get one SSIF header mapping
    question: What schema does a particular SSIF mapping use?
  - id: putCompaniesByCompanyIdSsifHeadersMappingsById
    intent: Replace an SSIF header mapping
    question: How do I overwrite an existing SSIF mapping?
  - id: patchCompaniesByCompanyIdSsifHeadersMappingsById
    intent: Update an SSIF header mapping
    question: Can I change just the schema of an SSIF mapping?
  phrasing_ops: 6
  slug: smart-pension-ssifheadersmappings-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The SSIFImports API from Smart Pension — 7 operation(s) for ssifimports.
  name: Smart Pension SSIF Imports API
  phrasing_intents:
  - id: postCompaniesByCompanyIdSsifImportsBySsifImportIdAssignSsifHeadersMapping
    intent: Assign a column mapping to an SSIF import
    question: How do I map the columns of an SSIF file to the right fields?
  - id: postCompaniesByCompanyIdSsifImports
    intent: Upload an SSIF file for a company
    question: How do I upload a spreadsheet of SSIF data for a company?
  - id: getCompaniesByCompanyIdSsifImports
    intent: List SSIF imports for a company
    question: Which SSIF files has my company uploaded?
  - id: getCompaniesByCompanyIdSsifImportsBySsifImportIdFileHeaders
    intent: Get the column headers of an SSIF file
    question: What columns does the SSIF file I uploaded have?
  - id: getCompaniesByCompanyIdSsifImportsTemplate
    intent: Get the SSIF import template
    question: Where do I get the template for an SSIF import?
  - id: getCompaniesByCompanyIdSsifImportsBySsifImportId
    intent: Get an SSIF import
    question: Has my SSIF import been processed yet?
  - id: getCompaniesByCompanyIdSsifImportsBySsifImportIdSsifImportMissingEmployees
    intent: List employees missing from an SSIF import
    question: Which employees are missing from my SSIF import?
  - id: getCompaniesByCompanyIdSsifImportsBySsifImportIdSsifImportResults
    intent: List results of an SSIF import
    question: What happened when my SSIF import was processed?
  phrasing_ops: 8
  slug: smart-pension-ssifimports-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The StagingDate API from Smart Pension — 1 operation(s) for stagingdate.
  name: Smart Pension Staging Date API
  phrasing_intents:
  - id: getTprStagingDate
    intent: Get the staging date for a TP
    question: When is the next staging date for a TP?
  phrasing_ops: 1
  slug: smart-pension-stagingdate-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The Subaccount Groups Valuations API from Smart Pension — 2 operation(s) for subaccount groups valuations.
  name: Smart Pension Subaccount Groups Valuations API
  phrasing_intents:
  - id: getCompaniesByCompanyIdEmployeesByEmployeeIdSubaccountGroupsValuations
    intent: Get subaccount group valuations for an employee
    question: What are the valuations of each subaccount group for one employee?
  - id: getEmployeesSubaccountGroupsValuations
    intent: Get subaccount group valuations for all employees
    question: What are the subaccount group valuations across every employee?
  phrasing_ops: 2
  slug: smart-pension-subaccount-groups-valuations-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The Subaccounts API from Smart Pension — 3 operation(s) for subaccounts.
  name: Smart Pension Subaccounts API
  phrasing_intents:
  - id: getCompaniesByCompanyIdEmployeesByEmployeeIdSubaccountsByUuidDefaultFundSplits
    intent: Get an employee's default fund splits
    question: What default fund splits are set on a subaccount?
  - id: getCompaniesByCompanyIdEmployeesByEmployeeIdSubaccountsByUuid
    intent: Get an employee subaccount
    question: What is the balance and status of an employee's subaccount?
  - id: getCompaniesByCompanyIdEmployeesByEmployeeIdSubaccounts
    intent: List an employee's subaccounts
    question: Which subaccounts does an employee have?
  phrasing_ops: 3
  slug: smart-pension-subaccounts-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The Summaries API from Smart Pension — 4 operation(s) for summaries.
  name: Smart Pension Summaries API
  phrasing_intents:
  - id: getCompaniesByCompanyIdContributionsSummaryPayable
    intent: Get a company's payable contributions summary
    question: What does my company owe in pension contributions this month?
  - id: getCompaniesByCompanyIdContributionsSummary
    intent: Get a company's overall contributions summary
    question: What are the total contributions for a company?
  - id: getCompaniesByCompanyIdContributionsSummaryTotals
    intent: Get a company's contributions totals
    question: What are the grand totals of contributions for a company?
  - id: getCompaniesByCompanyIdEmployeesByEmployeeIdContributionsSummary
    intent: Get an employee's contributions summary
    question: How much has one employee contributed to pension?
  phrasing_ops: 4
  slug: smart-pension-summaries-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The Switches API from Smart Pension — 3 operation(s) for switches.
  name: Smart Pension Switches API
  phrasing_intents:
  - id: getCompaniesByCompanyIdEmployeesByEmployeeIdSwitchesDelayability
    intent: Check whether a switch is delayed
    question: Is a switch for this employee currently delayed?
  - id: postCompaniesByCompanyIdEmployeesByEmployeeIdSwitchesRequestForCurrentHoldings
    intent: Request current holdings for a switch
    question: How do I get the current holdings for a switch between subaccounts?
  - id: postCompaniesByCompanyIdEmployeesByEmployeeIdSwitchesRequestMonetary
    intent: Switch a monetary amount between subaccounts
    question: How do I move a specific amount between subaccounts for an employee switch?
  phrasing_ops: 3
  slug: smart-pension-switches-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The Tasks API from Smart Pension — 2 operation(s) for tasks.
  name: Smart Pension Tasks API
  phrasing_intents:
  - id: getCompaniesByCompanyIdEmployeesByEmployeeIdTasks
    intent: List a company's tasks for one employee
    question: What tasks are assigned to a specific employee at a company?
  - id: getCompaniesByCompanyIdTasks
    intent: List a company's tasks
    question: What tasks are assigned across a company?
  phrasing_ops: 2
  slug: smart-pension-tasks-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The Tax Preview API from Smart Pension — 1 operation(s) for tax preview.
  name: Smart Pension Tax Preview API
  phrasing_intents:
  - id: getCompaniesByIdEmployeesByEmployeeIdBenefitCategoriesByBenefitRuleSetIdTaxPreview
    intent: Preview tax on a benefit category
    question: How much tax would an employee pay on a benefit under a rule set?
  phrasing_ops: 1
  slug: smart-pension-tax-preview-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The TaxInformationChange API from Smart Pension — 1 operation(s) for taxinformationchange.
  name: Smart Pension Tax Information Change API
  phrasing_intents:
  - id: getCompaniesByCompanyIdEmployeesByEmployeeIdTaxInformationChange
    intent: List a company employee's tax information change
    question: Has this employee's tax information changed recently?
  phrasing_ops: 1
  slug: smart-pension-taxinformationchange-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The TaxResidence API from Smart Pension — 1 operation(s) for taxresidence.
  name: Smart Pension Tax Residence API
  phrasing_intents:
  - id: postCompaniesByCompanyIdEmployeesByEmployeeIdTaxResidence
    intent: Record an employee's country of birth and US tax status
    question: How do I record a new hire's birth country and US tax status?
  - id: getCompaniesByCompanyIdEmployeesByEmployeeIdTaxResidence
    intent: Get an employee's tax residence
    question: Which country of birth and US tax status is on file for an employee?
  - id: putCompaniesByCompanyIdEmployeesByEmployeeIdTaxResidence
    intent: Replace an employee's tax residence
    question: How do I overwrite an employee's country of birth and US tax status?
  - id: patchCompaniesByCompanyIdEmployeesByEmployeeIdTaxResidence
    intent: Update an employee's tax residence
    question: Can I change just the US taxpayer ID on an employee's tax residence?
  phrasing_ops: 4
  slug: smart-pension-taxresidence-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The ThirdPartyPaymentProvider API from Smart Pension — 1 operation(s) for thirdpartypaymentprovider.
  name: Smart Pension Third Party Payment Provider API
  phrasing_intents:
  - id: deleteCompaniesByCompanyIdThirdPartyPaymentProvidersById
    intent: Remove a third-party payment provider from a company
    question: How do I disconnect a third-party payment provider from a company?
  phrasing_ops: 1
  slug: smart-pension-thirdpartypaymentprovider-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The ThirdPartyPaymentProviders API from Smart Pension — 3 operation(s) for thirdpartypaymentproviders.
  name: Smart Pension Third Party Payment Providers API
  phrasing_intents:
  - id: getCompaniesByCompanyIdThirdPartyPaymentProvidersById
    intent: Get a third-party payment provider
    question: How do I look up one third-party payment provider for a company?
  - id: getCompaniesByCompanyIdThirdPartyPaymentProviders
    intent: List a company's third-party payment providers
    question: Which third-party payment providers are set up for a company?
  - id: getCompaniesByCompanyIdThirdPartyPaymentProvidersByIdSensitiveData
    intent: Get sensitive data for a payment provider
    question: How do I see the bank account details behind a payment provider?
  phrasing_ops: 3
  slug: smart-pension-thirdpartypaymentproviders-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The TodoItems API from Smart Pension — 2 operation(s) for todoitems.
  name: Smart Pension Todo Items API
  phrasing_intents:
  - id: patchCompaniesByCompanyIdEmployeesByEmployeeIdTodoItemsComplete
    intent: Mark todo items complete
    question: How do I mark todo items as complete for an employee?
  - id: getCompaniesByCompanyIdEmployeesByEmployeeIdTodoItems
    intent: List todo items for an employee
    question: What todo items does an employee have?
  phrasing_ops: 2
  slug: smart-pension-todoitems-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The Tokens API from Smart Pension — 4 operation(s) for tokens.
  name: Smart Pension Tokens API
  phrasing_intents:
  - id: getEmployeeCallbacksSmartpension
    intent: Get the callback URL for Smart Pension
    question: Where does Smart Pension send its employee callback?
  - id: getOauthTokenInfo
    intent: Get information about the current OAuth token
    question: What scope does my current OAuth token have?
  - id: postOauthToken
    intent: Request an OAuth access token
    question: How do I get an access token for the Smart Pension API?
  - id: postRefreshToken
    intent: Refresh an expired OAuth token
    question: How do I get a new access token when the old one expired?
  phrasing_ops: 4
  slug: smart-pension-tokens-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The TotalFundsAMCs API from Smart Pension — 1 operation(s) for totalfundsamcs.
  name: Smart Pension Total Funds AM Cs API
  phrasing_intents:
  - id: getCompaniesByCompanyIdTotalFundsAmcs
    intent: List total funds AMCs for a company
    question: Which asset management companies manage a company's total funds?
  phrasing_ops: 1
  slug: smart-pension-totalfundsamcs-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The Transactions API from Smart Pension — 2 operation(s) for transactions.
  name: Smart Pension Transactions API
  phrasing_intents:
  - id: getCompaniesByCompanyIdEmployeesByEmployeeIdTransactionsByTransactionTypeByTransactionId
    intent: Get one transaction for an employee
    question: How do I look up a single transaction for an employee?
  - id: getCompaniesByCompanyIdEmployeesByEmployeeIdTransactions
    intent: List an employee's transactions
    question: What transactions has an employee made?
  phrasing_ops: 2
  slug: smart-pension-transactions-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The TransferIn API from Smart Pension — 2 operation(s) for transferin.
  name: Smart Pension Transfer In API
  phrasing_intents:
  - id: getCompaniesByCompanyIdEmployeesByEmployeeIdTransferInsById
    intent: Get one transfer-in
    question: Has a particular transfer-in been processed for an employee?
  - id: getCompaniesByCompanyIdEmployeesByEmployeeIdTransferIns
    intent: List transfer-ins for an employee
    question: Which transfer-ins have been processed for an employee?
  phrasing_ops: 2
  slug: smart-pension-transferin-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The TransferMoneyReview API from Smart Pension — 1 operation(s) for transfermoneyreview.
  name: Smart Pension Transfer Money Review API
  phrasing_intents:
  - id: postCompaniesByCompanyIdEmployeesByEmployeeIdTransferMoneyReview
    intent: Review a transfer for an employee
    question: Can I review a transfer made for an employee before it goes through?
  phrasing_ops: 1
  slug: smart-pension-transfermoneyreview-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The UltimateBeneficialOwnerAndConfiguration API from Smart Pension — 1 operation(s) for ultimatebeneficialownerandconfiguration.
  name: Smart Pension Ultimate Beneficial Owner And Configuration API
  phrasing_intents:
  - id: postCompaniesByCompanyIdUltimateBeneficialOwnerAndConfiguration
    intent: Create a company's ultimate beneficial owner configuration
    question: How do I record the ultimate beneficial owners for a new company?
  - id: getCompaniesByCompanyIdUltimateBeneficialOwnerAndConfiguration
    intent: Get a company's ultimate beneficial owner configuration
    question: Who are the ultimate beneficial owners of a company?
  - id: putCompaniesByCompanyIdUltimateBeneficialOwnerAndConfiguration
    intent: Replace a company's ultimate beneficial owner configuration
    question: How do I replace the full beneficial ownership configuration for a company?
  - id: patchCompaniesByCompanyIdUltimateBeneficialOwnerAndConfiguration
    intent: Update a company's ultimate beneficial owner configuration
    question: Can I change just one beneficial owner on a company's configuration?
  phrasing_ops: 4
  slug: smart-pension-ultimatebeneficialownerandconfiguration-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The UltimateBeneficialOwners API from Smart Pension — 2 operation(s) for ultimatebeneficialowners.
  name: Smart Pension Ultimate Beneficial Owners API
  phrasing_intents:
  - id: getCompaniesByCompanyIdUltimateBeneficialOwnersById
    intent: Get one ultimate beneficial owner
    question: How do I look up a single ultimate beneficial owner of a company?
  - id: getCompaniesByCompanyIdUltimateBeneficialOwners
    intent: List a company's ultimate beneficial owners
    question: Which ultimate beneficial owners are on file for a company?
  phrasing_ops: 2
  slug: smart-pension-ultimatebeneficialowners-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The Urls API from Smart Pension — 1 operation(s) for urls.
  name: Smart Pension URLS API
  phrasing_intents:
  - id: getUrls
    intent: List the API endpoint URLs
    question: Which endpoints does the Smart Pension API expose?
  phrasing_ops: 1
  slug: smart-pension-urls-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The User API from Smart Pension — 3 operation(s) for user.
  name: Smart Pension User API
  phrasing_intents:
  - id: postAdvisersByAdviserIdUsers
    intent: Create a user under an adviser
    question: How do I add a new customer user to a financial adviser?
  - id: getAdvisersByAdviserIdUsers
    intent: List the users under an adviser
    question: Which users are assigned to a financial adviser?
  - id: deleteAdvisersByAdviserIdUsersById
    intent: Delete a user from an adviser
    question: How do I remove a customer user from a financial adviser?
  - id: getAdvisersByAdviserIdUsersById
    intent: Get one user of an adviser
    question: How do I look up a single customer user on an adviser?
  - id: putAdvisersByAdviserIdUsersById
    intent: Replace a user of an adviser
    question: How do I overwrite a user's details on an adviser?
  - id: patchAdvisersByAdviserIdUsersById
    intent: Update a user of an adviser
    question: How do I change just an email on a customer user under an adviser?
  - id: getUsersSession
    intent: Get my own user session
    question: How do I see which user account my session is signed in as?
  phrasing_ops: 7
  slug: smart-pension-user-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The Valuations API from Smart Pension — 4 operation(s) for valuations.
  name: Smart Pension Valuations API
  phrasing_intents:
  - id: postCompaniesByCompanyIdEmployeesByEmployeeIdValuations
    intent: Create a valuation for a company employee
    question: How do I record a new valuation for an employee at a company?
  - id: getCompaniesByCompanyIdEmployeesByEmployeeIdValuations
    intent: List a company employee's valuations
    question: What is the current valuation of one employee at a company?
  - id: getCompaniesByCompanyIdEmployeesByEmployeeIdValuationsById
    intent: Get one valuation of a company employee
    question: What are the details of a specific valuation for an employee at a company?
  - id: postEmployeesValuations
    intent: Create a valuation for any employee
    question: How do I create a valuation for an employee without naming a company?
  - id: getEmployeesValuations
    intent: List valuations across all employees
    question: Can I see valuations for every employee across the company?
  - id: getEmployeesValuationsById
    intent: Get one valuation across all employees
    question: What are the details of a specific valuation across employees?
  phrasing_ops: 6
  slug: smart-pension-valuations-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The Bank Account Details API from Smart Pension — 4 operation(s) for bank account details.
  name: Smart Pension Bank Account Details API
  phrasing_intents:
  - id: postCompaniesByCompanyIdBankAccountDetails
    intent: Add bank account details for a company
    question: How do I add a company's bank account details?
  - id: getCompaniesByCompanyIdBankAccountDetails
    intent: Get a company's bank account details
    question: What bank account details are on file for a company?
  - id: deleteCompaniesByCompanyIdBankAccountDetailsById
    intent: Delete a company's bank account details
    question: How do I remove a company's bank account details?
  - id: getCompaniesByCompanyIdBankAccountDetailsById
    intent: Get one bank account detail record
    question: Can I fetch a single bank account detail record?
  - id: putCompaniesByCompanyIdBankAccountDetailsById
    intent: Replace a company's bank account details
    question: How do I overwrite a company's bank account details in full?
  - id: patchCompaniesByCompanyIdBankAccountDetailsById
    intent: Update a company's bank account details
    question: Can I change just the account name on a company's bank record?
  - id: getCompaniesByCompanyIdBankAccountDetailsManagable
    intent: List bank account details a company can manage
    question: Which bank account details can a company manage itself?
  - id: getCompaniesByCompanyIdBankAccountDetailsByBankAccountDetailIdSensitiveData
    intent: Get sensitive bank account data
    question: Can I read the actual account number of a bank record?
  phrasing_ops: 8
  slug: smart-pension-bank-account-details-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The Company Lookup API from Smart Pension — 2 operation(s) for company lookup.
  name: Smart Pension Company Lookup API
  phrasing_intents:
  - id: getCompanyLookupsByCountryCodeById
    intent: Look up a company by country and ID
    question: Can I look up a company by its country code and ID?
  - id: getCompanyLookupsById
    intent: Look up a company by ID
    question: How do I look up a company registration record by its lookup ID?
  phrasing_ops: 2
  slug: smart-pension-company-lookup-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The Feature Flags API from Smart Pension — 1 operation(s) for feature flags.
  name: Smart Pension Feature Flags API
  phrasing_intents:
  - id: getFeatureFlags
    intent: List feature flags
    question: Which feature flags are enabled in Keystone?
  phrasing_ops: 1
  slug: smart-pension-feature-flags-api
- baseURL: https://api.autoenrolment.co.uk
  baseurl_source: declared
  description: The Verification Checks API from Smart Pension — 3 operation(s) for verification checks.
  name: Smart Pension Verification Checks API
  phrasing_intents:
  - id: postVerificationChecksGenerateVerificationUrl
    intent: Generate a verification link
    question: How do I send a verification link to a user?
  - id: getVerificationChecksState
    intent: Check verification check results
    question: Has a user passed the verification checks?
  - id: getVerificationChecksVerificationUrl
    intent: Get a verification link
    question: Can I retrieve the verification link I sent earlier?
  phrasing_ops: 3
  slug: smart-pension-verification-checks-api
artifact_total: 308
collections:
- collection_type: open
  name: Keystone Account Claiming API
  slug: open-smart-pension-account-claiming-api
- collection_type: open
  name: Keystone Accounts API
  slug: open-smart-pension-accounts-api
- collection_type: open
  name: Keystone Account Subaccounts Switch Plans API
  slug: open-smart-pension-accountsubaccountsswitchplans-api
- collection_type: open
  name: Keystone Additional Tax Residences API
  slug: open-smart-pension-additionaltaxresidences-api
- collection_type: open
  name: Keystone Add Money Forms API
  slug: open-smart-pension-addmoneyforms-api
- collection_type: open
  name: Keystone Adviser API
  slug: open-smart-pension-adviser-api
- collection_type: open
  name: Keystone Adviser Companies API
  slug: open-smart-pension-advisercompanies-api
- collection_type: open
  name: Keystone Adviser Exports API
  slug: open-smart-pension-adviserexports-api
- collection_type: open
  name: Keystone Adviser Invitations API
  slug: open-smart-pension-adviserinvitations-api
- collection_type: open
  name: Keystone Advisers API
  slug: open-smart-pension-advisers-api
- collection_type: open
  name: Keystone Assessments API
  slug: open-smart-pension-assessments-api
- collection_type: open
  name: Keystone Available Funds API
  slug: open-smart-pension-availablefunds-api
- collection_type: open
  name: Keystone Available Glidepath API
  slug: open-smart-pension-availableglidepath-api
- collection_type: open
  name: Keystone Available Withdrawal Options API
  slug: open-smart-pension-availablewithdrawaloptions-api
- collection_type: open
  name: Keystone Bank Account Detail API
  slug: open-smart-pension-bankaccountdetail-api
- collection_type: open
  name: Keystone Bank Account Details API
  slug: open-smart-pension-bankaccountdetails-api
- collection_type: open
  name: Keystone Batch API
  slug: open-smart-pension-batch-api
- collection_type: open
  name: Keystone Benefit API
  slug: open-smart-pension-benefit-api
- collection_type: open
  name: Keystone Benefit Categories API
  slug: open-smart-pension-benefitcategories-api
- collection_type: open
  name: Keystone Benefit Check Results API
  slug: open-smart-pension-benefitcheckresults-api
- collection_type: open
  name: Keystone Benefit Evidence Types API
  slug: open-smart-pension-benefitevidencetypes-api
- collection_type: open
  name: Keystone Benefit Form API
  slug: open-smart-pension-benefitform-api
- collection_type: open
  name: Keystone Benefit Group Auto Allocator Results API
  slug: open-smart-pension-benefitgroupautoallocatorresults-api
- collection_type: open
  name: Keystone Benefit Groups API
  slug: open-smart-pension-benefitgroups-api
- collection_type: open
  name: Keystone Benefit Money Out State API
  slug: open-smart-pension-benefitmoneyoutstate-api
- collection_type: open
  name: Keystone Benefits API
  slug: open-smart-pension-benefits-api
- collection_type: open
  name: Keystone Benefit Schedule API
  slug: open-smart-pension-benefitschedule-api
- collection_type: open
  name: Keystone Benefit Statements API
  slug: open-smart-pension-benefitstatements-api
- collection_type: open
  name: Keystone Cities API
  slug: open-smart-pension-cities-api
- collection_type: open
  name: Keystone Companies API
  slug: open-smart-pension-companies-api
- collection_type: open
  name: Keystone Company API
  slug: open-smart-pension-company-api
- collection_type: open
  name: Keystone Company Automations API
  slug: open-smart-pension-companyautomations-api
- collection_type: open
  name: Keystone Company Branding API
  slug: open-smart-pension-companybranding-api
- collection_type: open
  name: Keystone Company Branding Stocks API
  slug: open-smart-pension-companybrandingstocks-api
- collection_type: open
  name: Keystone Company Exports API
  slug: open-smart-pension-companyexports-api
- collection_type: open
  name: Keystone Company Fees API
  slug: open-smart-pension-companyfees-api
- collection_type: open
  name: Keystone Company Lookup API
  slug: open-smart-pension-companylookup-api
- collection_type: open
  name: Keystone Company Lookups API
  slug: open-smart-pension-companylookups-api
- collection_type: open
  name: Keystone Company Rules API
  slug: open-smart-pension-companyrules-api
- collection_type: open
  name: Keystone Company Scheme Details API
  slug: open-smart-pension-companyschemedetails-api
- collection_type: open
  name: Keystone Constants API
  slug: open-smart-pension-constants-api
- collection_type: open
  name: Keystone Contribution API
  slug: open-smart-pension-contribution-api
- collection_type: open
  name: Keystone Contributions API
  slug: open-smart-pension-contributions-api
- collection_type: open
  name: Keystone Countries API
  slug: open-smart-pension-countries-api
- collection_type: open
  name: Keystone Currency API
  slug: open-smart-pension-currency-api
- collection_type: open
  name: Keystone Custom App Styling API
  slug: open-smart-pension-customappstyling-api
- collection_type: open
  name: Keystone Customer API
  slug: open-smart-pension-customer-api
- collection_type: open
  name: Keystone Customer Lead API
  slug: open-smart-pension-customerlead-api
- collection_type: open
  name: Keystone Declaration Of Compliance Employee Totals API
  slug: open-smart-pension-declarationofcomplianceemployeetotals-api
- collection_type: open
  name: Keystone Discounted Valuation API
  slug: open-smart-pension-discountedvaluation-api
- collection_type: open
  name: Keystone Discovery API
  slug: open-smart-pension-discovery-api
- collection_type: open
  name: Keystone Documents API
  slug: open-smart-pension-documents-api
- collection_type: open
  name: Keystone Economic Zone API
  slug: open-smart-pension-economiczone-api
- collection_type: open
  name: Keystone Employee API
  slug: open-smart-pension-employee-api
- collection_type: open
  name: Keystone Employee Configuration API
  slug: open-smart-pension-employeeconfiguration-api
- collection_type: open
  name: Keystone Employee External Pensions API
  slug: open-smart-pension-employeeexternalpensions-api
- collection_type: open
  name: Keystone Employee Fund Holdings API
  slug: open-smart-pension-employeefundholdings-api
- collection_type: open
  name: Keystone Employee Rate Recommendation API
  slug: open-smart-pension-employeeraterecommendation-api
- collection_type: open
  name: Keystone Employee Verification Checks API
  slug: open-smart-pension-employeeverificationchecks-api
- collection_type: open
  name: Keystone Employment Category API
  slug: open-smart-pension-employmentcategory-api
- collection_type: open
  name: Keystone Employment Periods API
  slug: open-smart-pension-employmentperiods-api
- collection_type: open
  name: Keystone Enrolment API
  slug: open-smart-pension-enrolment-api
- collection_type: open
  name: Keystone Enrolment Employees API
  slug: open-smart-pension-enrolmentemployees-api
- collection_type: open
  name: Keystone Envelopes API
  slug: open-smart-pension-envelopes-api
- collection_type: open
  name: Keystone Envelope Signing API
  slug: open-smart-pension-envelopesigning-api
- collection_type: open
  name: Keystone Estimate Benefit Valuations API
  slug: open-smart-pension-estimatebenefitvaluations-api
- collection_type: open
  name: Keystone Exports API
  slug: open-smart-pension-exports-api
- collection_type: open
  name: Keystone Expression Of Wish API
  slug: open-smart-pension-expressionofwish-api
- collection_type: open
  name: Keystone External Employee Data Availability API
  slug: open-smart-pension-externalemployeedataavailability-api
- collection_type: open
  name: Keystone Feature Flags API
  slug: open-smart-pension-featureflags-api
- collection_type: open
  name: Keystone Funds API
  slug: open-smart-pension-funds-api
- collection_type: open
  name: Keystone Fund Splits API
  slug: open-smart-pension-fundsplits-api
- collection_type: open
  name: Keystone Glidepaths API
  slug: open-smart-pension-glidepaths-api
- collection_type: open
  name: Keystone Group API
  slug: open-smart-pension-group-api
- collection_type: open
  name: Keystone Historical Contribution API
  slug: open-smart-pension-historicalcontribution-api
- collection_type: open
  name: Keystone Historical Contributions API
  slug: open-smart-pension-historicalcontributions-api
- collection_type: open
  name: Keystone Historical Transfer In API
  slug: open-smart-pension-historicaltransferin-api
- collection_type: open
  name: Keystone Historical Transfer Ins API
  slug: open-smart-pension-historicaltransferins-api
- collection_type: open
  name: Keystone Identity API
  slug: open-smart-pension-identity-api
- collection_type: open
  name: Keystone Import API
  slug: open-smart-pension-import-api
- collection_type: open
  name: Keystone Income Adequacy Projection API
  slug: open-smart-pension-incomeadequacyprojection-api
- collection_type: open
  name: Keystone Individual API
  slug: open-smart-pension-individual-api
- collection_type: open
  name: Keystone Investments Performance API
  slug: open-smart-pension-investmentsperformance-api
- collection_type: open
  name: Keystone Jwks API
  slug: open-smart-pension-jwks-api
- collection_type: open
  name: Keystone Later Life Projection API
  slug: open-smart-pension-laterlifeprojection-api
- collection_type: open
  name: Keystone Legal Bank Location API
  slug: open-smart-pension-legalbanklocation-api
- collection_type: open
  name: Keystone Letter API
  slug: open-smart-pension-letter-api
- collection_type: open
  name: Keystone Letters API
  slug: open-smart-pension-letters-api
- collection_type: open
  name: Keystone Mandate Charge Schedule API
  slug: open-smart-pension-mandatechargeschedule-api
- collection_type: open
  name: Keystone Mandates API
  slug: open-smart-pension-mandates-api
- collection_type: open
  name: Keystone Marketing Preference API
  slug: open-smart-pension-marketingpreference-api
- collection_type: open
  name: Keystone Membership Fees API
  slug: open-smart-pension-membershipfees-api
- collection_type: open
  name: Keystone Mobile App Versions API
  slug: open-smart-pension-mobileappversions-api
- collection_type: open
  name: Keystone Modeller Projections API
  slug: open-smart-pension-modellerprojections-api
- collection_type: open
  name: Keystone Money Summary API
  slug: open-smart-pension-moneysummary-api
- collection_type: open
  name: Keystone Nationalities API
  slug: open-smart-pension-nationalities-api
- collection_type: open
  name: Keystone Next Pay Period Date API
  slug: open-smart-pension-nextpayperioddate-api
- collection_type: open
  name: Keystone Notifications API
  slug: open-smart-pension-notifications-api
- collection_type: open
  name: Keystone Notifications Accounts API
  slug: open-smart-pension-notificationsaccounts-api
- collection_type: open
  name: Keystone Onboarding API
  slug: open-smart-pension-onboarding-api
- collection_type: open
  name: Keystone Opt In Request API
  slug: open-smart-pension-optinrequest-api
- collection_type: open
  name: Keystone Overfunding Thresholds API
  slug: open-smart-pension-overfundingthresholds-api
- collection_type: open
  name: Keystone Page Visit API
  slug: open-smart-pension-pagevisit-api
- collection_type: open
  name: Keystone Paid In Amounts API
  slug: open-smart-pension-paidinamounts-api
- collection_type: open
  name: Keystone Password API
  slug: open-smart-pension-password-api
- collection_type: open
  name: Keystone Payment API
  slug: open-smart-pension-payment-api
- collection_type: open
  name: Keystone Payment Approvals API
  slug: open-smart-pension-paymentapprovals-api
- collection_type: open
  name: Keystone Payroll configuration details API
  slug: open-smart-pension-payroll-configuration-details-api
- collection_type: open
  name: Keystone Payroll configurations API
  slug: open-smart-pension-payroll-configurations-api
- collection_type: open
  name: Keystone Payroll Configuration API
  slug: open-smart-pension-payrollconfiguration-api
- collection_type: open
  name: Keystone Payroll Configuration Detail API
  slug: open-smart-pension-payrollconfigurationdetail-api
- collection_type: open
  name: Keystone Pension Forecast API
  slug: open-smart-pension-pensionforecast-api
- collection_type: open
  name: Keystone Pension Forecast Inputs API
  slug: open-smart-pension-pensionforecastinputs-api
- collection_type: open
  name: Keystone Pensionlab Consent API
  slug: open-smart-pension-pensionlabconsent-api
- collection_type: open
  name: Keystone Portfolios API
  slug: open-smart-pension-portfolios-api
- collection_type: open
  name: Keystone Postponement API
  slug: open-smart-pension-postponement-api
- collection_type: open
  name: Keystone Projection API
  slug: open-smart-pension-projection-api
- collection_type: open
  name: Keystone Referrals API
  slug: open-smart-pension-referrals-api
- collection_type: open
  name: Keystone Regular Income Projection API
  slug: open-smart-pension-regularincomeprojection-api
- collection_type: open
  name: Keystone Role API
  slug: open-smart-pension-role-api
- collection_type: open
  name: Keystone Scheme API
  slug: open-smart-pension-scheme-api
- collection_type: open
  name: Keystone Schemes Available Currencies API
  slug: open-smart-pension-schemesavailablecurrencies-api
- collection_type: open
  name: Keystone SSIF Import API
  slug: open-smart-pension-ssif-import-api
- collection_type: open
  name: Keystone SSIF Headers Mappings API
  slug: open-smart-pension-ssifheadersmappings-api
- collection_type: open
  name: Keystone SSIF Imports API
  slug: open-smart-pension-ssifimports-api
- collection_type: open
  name: Keystone Staging Date API
  slug: open-smart-pension-stagingdate-api
- collection_type: open
  name: Keystone Subaccount Groups Valuations API
  slug: open-smart-pension-subaccount-groups-valuations-api
- collection_type: open
  name: Keystone Subaccounts API
  slug: open-smart-pension-subaccounts-api
- collection_type: open
  name: Keystone Summaries API
  slug: open-smart-pension-summaries-api
- collection_type: open
  name: Keystone Switches API
  slug: open-smart-pension-switches-api
- collection_type: open
  name: Keystone Tasks API
  slug: open-smart-pension-tasks-api
- collection_type: open
  name: Keystone Tax Information Change API
  slug: open-smart-pension-taxinformationchange-api
- collection_type: open
  name: Keystone Tax Residence API
  slug: open-smart-pension-taxresidence-api
- collection_type: open
  name: Keystone Third Party Payment Provider API
  slug: open-smart-pension-thirdpartypaymentprovider-api
- collection_type: open
  name: Keystone Third Party Payment Providers API
  slug: open-smart-pension-thirdpartypaymentproviders-api
- collection_type: open
  name: Keystone Todo Items API
  slug: open-smart-pension-todoitems-api
- collection_type: open
  name: Keystone Tokens API
  slug: open-smart-pension-tokens-api
- collection_type: open
  name: Keystone Total Funds AM Cs API
  slug: open-smart-pension-totalfundsamcs-api
- collection_type: open
  name: Keystone Transactions API
  slug: open-smart-pension-transactions-api
- collection_type: open
  name: Keystone Transfer In API
  slug: open-smart-pension-transferin-api
- collection_type: open
  name: Keystone Ultimate Beneficial Owner And Configuration API
  slug: open-smart-pension-ultimatebeneficialownerandconfiguration-api
- collection_type: open
  name: Keystone Ultimate Beneficial Owners API
  slug: open-smart-pension-ultimatebeneficialowners-api
- collection_type: open
  name: Keystone URLS API
  slug: open-smart-pension-urls-api
- collection_type: open
  name: Keystone User API
  slug: open-smart-pension-user-api
- collection_type: open
  name: Keystone Valuations API
  slug: open-smart-pension-valuations-api
- collection_type: open
  name: Keystone Verification Checks API
  slug: open-smart-pension-verificationchecks-api
common:
- group: commercial
  href: https://artifacts.apis.io/smart-pension/plans/smart-pension-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/smart-pension-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/smart-pension/capabilities/smart-pension-capability-edges.yml
  title: Smart Pension Business Capability Map
  type: CapabilityMap
  url: capabilities/smart-pension-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/smart-pension/mcp/smart-pension-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/smart-pension-mcp.yml
- group: agent
  href: https://artifacts.apis.io/smart-pension/agentic-access/smart-pension-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/smart-pension-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/smart-pension/security/smart-pension-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smart-pension-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.smartpension.co.uk/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.autoenrolment.co.uk/smart
- group: docs
  title: ''
  type: Documentation
  url: https://developers.autoenrolment.co.uk/smart
- group: docs
  title: ''
  type: APIReference
  url: https://developers.autoenrolment.co.uk/smart
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.autoenrolment.co.uk/smart/7756f9f9959a5-getting-started
- group: operate
  title: ''
  type: Support
  url: https://www.smartpension.co.uk/support/en/
- group: company
  title: ''
  type: Blog
  url: https://www.smartpension.co.uk/news-and-insights
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/smartpension
- group: commercial
  title: ''
  type: Pricing
  url: https://www.smartpension.co.uk/charges
- group: start
  title: ''
  type: SignUp
  url: https://partner.autoenrolment.co.uk/partners/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.smartpension.co.uk/legal-compliance-pages/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.smartpension.co.uk/legal-compliance-pages/privacy-notice
- group: auth
  href: https://artifacts.apis.io/smart-pension/scopes/smart-pension-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/smart-pension-scopes.yml
- group: auth
  href: https://artifacts.apis.io/smart-pension/authentication/smart-pension-authentication.yml
  title: ''
  type: Authentication
  url: authentication/smart-pension-authentication.yml
- group: design
  href: https://artifacts.apis.io/smart-pension/conventions/smart-pension-conventions.yml
  title: ''
  type: Conventions
  url: conventions/smart-pension-conventions.yml
- group: design
  href: https://artifacts.apis.io/smart-pension/errors/smart-pension-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/smart-pension-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/smart-pension/rate-limits/smart-pension-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/smart-pension-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/smart-pension/lifecycle/smart-pension-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/smart-pension-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/smart-pension/changelog/smart-pension-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/smart-pension-changelog.yml
- group: design
  href: https://artifacts.apis.io/smart-pension/conformance/smart-pension-conformance.yml
  title: ''
  type: Conformance
  url: conformance/smart-pension-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.smart.co/
- group: auth
  href: https://artifacts.apis.io/smart-pension/security/smart-pension-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/smart-pension-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/smart-pension/security/smart-pension-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/smart-pension-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.smart.co/footer/responsible-disclosure-program-policy
- group: start
  href: https://artifacts.apis.io/smart-pension/sandbox/smart-pension-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/smart-pension-sandbox.yml
- group: design
  href: https://artifacts.apis.io/smart-pension/data-model/smart-pension-data-model.yml
  title: ''
  type: DataModel
  url: data-model/smart-pension-data-model.yml
- group: build
  href: https://artifacts.apis.io/smart-pension/examples/smart-pension-keystone-examples.yml
  title: ''
  type: Examples
  url: examples/smart-pension-keystone-examples.yml
- group: other
  href: https://artifacts.apis.io/smart-pension/overlays/smart-pension-keystone-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/smart-pension-keystone-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/smart-pension/well-known/smart-pension-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/smart-pension-well-known.yml
- group: agent
  href: https://artifacts.apis.io/smart-pension/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/smart-pension/llms/smart-pension-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/smart-pension-llms.txt
- group: build
  href: https://artifacts.apis.io/smart-pension/packages/smart-pension-packages.yml
  title: ''
  type: Packages
  url: packages/smart-pension-packages.yml
- group: commercial
  href: https://artifacts.apis.io/smart-pension/terms/smart-pension-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/smart-pension-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/smart-pension/privacy/smart-pension-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/smart-pension-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/smart-pension/compliance/smart-pension-compliance.yml
  title: ''
  type: Attestations
  url: compliance/smart-pension-compliance.yml
- group: other
  href: https://artifacts.apis.io/smart-pension/eligibility/smart-pension-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/smart-pension-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/smart-pension/data-license/smart-pension-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/smart-pension-data-license.yml
created: '2026-08-05'
description: Smart Pension is a UK defined contribution workplace pension master trust operated by Smart Pension Limited (Smart Group), managing pensions for millions of UK savers on behalf of over 90,000 employers. Its API surface is the Keystone API — the same public REST API that powers Smart's own employer, employee and adviser portals — published by Keystone, Smart's proprietary savings administration platform, which also runs retirement solutions for financial institutions and governments outside the UK. The API lets payroll software, HR and employee-benefits platforms, advisers and banking apps create and manage companies (employers), employees (members), contributions, assessment and auto-enrolment data, postponements, opt-ins and opt-outs, valuations, funds and bank details, either as a full integration that provisions schemes end to end or as a light integration that posts PAPDIS contribution files. Authentication is OAuth 2.0 (authorization code for user-context apps, client credentials
  for machine-to-machine partners), with three sandboxed environments and self-serve partner registration.
finops:
- has_sources: true
  method: derived
  name: Smart Pension Finops
  primary_unit: ''
  service_category: ''
  slug: smart-pension-finops
  template: true
image: https://cdn.prod.website-files.com/5ce68aba5375cabb8f952335/5d8a243dcd466e77cc8dc3b6_Z-V12-Social-GeneralTile.png
layout: provider
modified: '2026-09-16'
name: Smart Pension
nav: Providers
network: true
overview: 'Smart Pension publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 149 APIs, including Account Claiming API, Accounts API, Account Subaccounts Switch Plans API, and 146 more. Tagged areas include Pensions, Retirement, Workplace Pension, Auto-Enrolment, and Payroll.


  The Smart Pension catalog on APIs.io includes 1 Spectral governance ruleset.


  Smart Pension''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 35 more developer resources.'
plans:
- name: Smart Pension Plans Pricing
  plan_count: 0
  slug: smart-pension-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 4
  name: Smart Pension Rate Limits
  slug: smart-pension-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Smart Pension API Rules
  rule_count: 54
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 15
  slug: smart-pension-rules
scopes:
- name: Smart Pension Scopes
  scope_count: 41
  slug: smart-pension-scopes
  summary_line: 41 scopes · authorizationCode/clientCredentials
score:
  band: strong
  composite: 60.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.9
      facet: regulatory
      mean: 18.8
      score: 44.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.49
  coverage:
    artifact_dirs: 41
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 31.8
    contract_quality: 53.4
    developer_ergonomics: 64.5
    discoverability: 66.1
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 60.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 149
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 44.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/smart-pension/smart-pension-2026-08-17T081929.png
security:
- kind: authentication
  name: Smart Pension Authentication
  slug: smart-pension-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Smart Pension Domain Security
  slug: smart-pension-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Smart Pension Vulnerability Disclosure
  slug: smart-pension-vulnerability-disclosure
  summary_line: Intigriti · security.txt · contact published
- kind: trust-center
  name: Smart Pension Trust Center
  slug: smart-pension-trust-center
  summary_line: ISO 27001:2022, SOC 2 Type 2
skill_count: 3
skills:
- name: Import a PAPDIS contribution file into Smart Pension
  slug: smart-pension-import-papdis-file
  url: https://artifacts.apis.io/smart-pension/skills/smart-pension-import-papdis-file.md
- name: Read a member's pension value for a banking or benefits app
  slug: smart-pension-read-member-pension-value
  url: https://artifacts.apis.io/smart-pension/skills/smart-pension-read-member-pension-value.md
- name: Submit payroll contributions to a Smart Pension scheme
  slug: smart-pension-submit-payroll-contributions
  url: https://artifacts.apis.io/smart-pension/skills/smart-pension-submit-payroll-contributions.md
slug: smart-pension
tags:
- Pensions
- Retirement
- Workplace Pension
- Auto-Enrolment
- Payroll
- Fintech
- Financial Services
- United Kingdom
- Master Trust
- Employee Benefits
- Contributions
- papdis
website: https://www.smartpension.co.uk/
---
