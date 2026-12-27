---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
    openapi_examples: partial
    operation_distinctiveness: mostly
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
  score: 20.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 83
  human_in_the_loop: 2
  name: KEBA Agentic Access
  operation_count: 150
  slug: keba-agentic-access
  summary_line: 150 operations · 83 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: KEBA API reference as listed on their Swagger UI page.
  name: KEBA API
  slug: keba-api
- baseURL: https://api.keba.com
  baseurl_source: declared
  description: The Account API from KEBA, for account.
  name: KEBA Account API
  phrasing_intents:
  - id: Account_PutApplicantHistory
    intent: Add a history note to an applicant
    question: How do I log a new history entry against an applicant?
  phrasing_ops: 1
  slug: keba-account-api
- baseURL: https://api.keba.com
  baseurl_source: declared
  description: The AccountCustomField API from KEBA, for accountcustomfield.
  name: KEBA Account Custom Field API
  phrasing_intents:
  - id: AccountCustomField_GetCustomFields
    intent: List a company's custom fields
    question: Which custom fields are defined for a company?
  - id: AccountCustomField_GetCustomFieldByAccountAndName
    intent: Get one company custom field
    question: What is the value of a specific custom field on a company?
  - id: AccountCustomField_PostCustomFieldByAccountAndName
    intent: Set a company custom field
    question: How do I set a custom field value on a company?
  phrasing_ops: 3
  slug: keba-accountcustomfield-api
- baseURL: https://api.keba.com
  baseurl_source: declared
  description: The AgnosticApplicants API from KEBA, for agnosticapplicants.
  name: KEBA Agnostic Applicants API
  phrasing_intents:
  - id: AgnosticApplicants_GetApplicantsByGlobalId
    intent: Get an applicant or mandator by global ID
    question: Can I look up an applicant's profile using its global ID?
  phrasing_ops: 1
  slug: keba-agnosticapplicants-api
- baseURL: https://api.keba.com
  baseurl_source: declared
  description: The API Key API from KEBA, for api key.
  name: KEBA API Key API
  phrasing_intents:
  - id: ApiKey_GetApiKey
    intent: Get an API key
    question: What access levels does a given API key have?
  - id: ApiKey_PostUpdateApiKey
    intent: Update an API key
    question: Can I disable an API key without deleting it?
  - id: ApiKey_DeleteApiKey
    intent: Delete an API key
    question: How do I permanently remove an API key?
  - id: ApiKey_PutCreateApiKey
    intent: Create an API key
    question: How do I generate a new API key for my account?
  phrasing_ops: 4
  slug: keba-api-key-api
- baseURL: https://api.keba.com
  baseurl_source: declared
  description: The API Keys API from KEBA, for api keys.
  name: KEBA API Keys API
  phrasing_intents:
  - id: ApiKeys_GetApiKeys
    intent: List API keys across all mandators
    question: Which API keys exist across every customer in eRecruiter?
  - id: getApiMandatorByMandatorIdApiKeys
    intent: List a mandator's API keys
    question: What API keys does one customer have?
  phrasing_ops: 2
  slug: keba-api-keys-api
- baseURL: https://api.keba.com
  baseurl_source: declared
  description: The Applicant API from KEBA, for applicant.
  name: KEBA Applicant API
  phrasing_intents:
  - id: Applicant_GetApplicantById
    intent: Get an applicant profile by ID
    question: How do I look up an applicant's profile using their ID?
  - id: Applicant_PostApplicant
    intent: Update an existing applicant profile
    question: How do I update an applicant's profile that already exists?
  - id: Applicant_DeleteApplicantById
    intent: Delete an applicant profile
    question: How do I delete an applicant's profile from the portal?
  - id: Applicant_GetApplicantByCredentials
    intent: Log in to an applicant's profile
    question: How does an applicant log in to their profile with their email and password?
  - id: Applicant_PutApplicant
    intent: Create a new applicant profile
    question: How do I create a new applicant profile through the API?
  - id: Applicant_PutAddCoverLetter
    intent: Add a cover letter to an applicant
    question: How do I attach a cover letter to an existing applicant?
  phrasing_ops: 6
  slug: keba-applicant-api
- baseURL: https://api.keba.com
  baseurl_source: declared
  description: The ApplicantActivities API from KEBA, for applicantactivities.
  name: KEBA Applicant Activities API
  phrasing_intents:
  - id: ApplicantActivities_GetActivites
    intent: List an applicant's activities
    question: What has happened in the hiring process for a particular applicant?
  phrasing_ops: 1
  slug: keba-applicantactivities-api
- baseURL: https://api.keba.com
  baseurl_source: declared
  description: The ApplicantActivity API from KEBA, for applicantactivity.
  name: KEBA Applicant Activity API
  phrasing_intents:
  - id: ApplicantActivity_GetActivity
    intent: Get one applicant activity
    question: How do I read a single interview or assessment activity on an applicant?
  - id: ApplicantActivity_PostActivity
    intent: Update an applicant activity
    question: Can I change the start or end time of an existing applicant activity?
  - id: ApplicantActivity_DeleteActivity
    intent: Delete an applicant activity
    question: How do I remove an interview or assessment activity from an applicant?
  - id: ApplicantActivity_PutActivity
    intent: Add an activity to an applicant
    question: How do I add a new interview or assessment to an applicant?
  phrasing_ops: 4
  slug: keba-applicantactivity-api
- baseURL: https://api.keba.com
  baseurl_source: declared
  description: The ApplicantCertificate API from KEBA, for applicantcertificate.
  name: KEBA Applicant Certificate API
  phrasing_intents:
  - id: ApplicantCertificate_GetApplicantCertificate
    intent: Get an applicant's certificate
    question: How do I look up one certificate on an applicant?
  - id: ApplicantCertificate_PostApplicantCertificate
    intent: Update an applicant's certificate
    question: How do I change the end date on an applicant's certificate?
  - id: ApplicantCertificate_DeleteApplicantCertificate
    intent: Delete an applicant's certificate
    question: How do I remove a certificate from an applicant?
  - id: ApplicantCertificate_PutApplicantCertificate
    intent: Add a certificate to an applicant
    question: How do I add a new certificate to an applicant?
  phrasing_ops: 4
  slug: keba-applicantcertificate-api
- baseURL: https://api.keba.com
  baseurl_source: declared
  description: The ApplicantCertificates API from KEBA, for applicantcertificates.
  name: KEBA Applicant Certificates API
  phrasing_intents:
  - id: ApplicantCertificates_GetApplicantCertificates
    intent: Get an applicant's certificates
    question: What certificates does a particular applicant hold?
  phrasing_ops: 1
  slug: keba-applicantcertificates-api
- baseURL: https://api.keba.com
  baseurl_source: declared
  description: The ApplicantCompass API from KEBA, for applicantcompass.
  name: KEBA Applicant Compass API
  phrasing_intents:
  - id: ApplicantCompass_Questions
    intent: Get the applicant compass questionnaire
    question: What questions does the applicant compass ask?
  - id: ApplicantCompass_InterestProfileById
    intent: Get an interest profile
    question: What does one interest profile contain?
  - id: ApplicantCompass_InterestProfilesForInterests
    intent: Find the best matching interest profiles
    question: Which interest profiles best match an applicant's answers?
  - id: ApplicantCompass_JobInsightById
    intent: Get a job insight
    question: What does a job insight reveal about a role?
  phrasing_ops: 4
  slug: keba-applicantcompass-api
- baseURL: https://api.keba.com
  baseurl_source: declared
  description: The ApplicantCustomField API from KEBA, for applicantcustomfield.
  name: KEBA Applicant Custom Field API
  phrasing_intents:
  - id: ApplicantCustomField_GetCustomField
    intent: Get a custom field value for an applicant
    question: What is the value of a custom field on an applicant's profile?
  - id: ApplicantCustomField_DeleteCustomField
    intent: Delete a custom field value from an applicant
    question: How do I clear a custom field value from an applicant's profile?
  - id: ApplicantCustomField_PostCustomField
    intent: Set a custom field value on an applicant
    question: How do I set a custom field value on an applicant?
  phrasing_ops: 3
  slug: keba-applicantcustomfield-api
- baseURL: https://api.keba.com
  baseurl_source: declared
  description: The ApplicantCustomFields API from KEBA, for applicantcustomfields.
  name: KEBA Applicant Custom Fields API
  phrasing_intents:
  - id: ApplicantCustomFields_GetCustomFields
    intent: Get an applicant's custom field values
    question: What custom field values are stored on a candidate's profile?
  phrasing_ops: 1
  slug: keba-applicantcustomfields-api
- baseURL: https://api.keba.com
  baseurl_source: declared
  description: The ApplicantCv API from KEBA, for applicantcv.
  name: KEBA Applicant Cv API
  phrasing_intents:
  - id: ApplicantCv_GetCv
    intent: Get an applicant's CV
    question: How do I download the CV attached to an applicant profile?
  - id: ApplicantCv_PutCv
    intent: Upload or replace an applicant's CV
    question: How do I upload a candidate's CV to their profile?
  - id: ApplicantCv_PostCv
    intent: Create an applicant's CV
    question: Can I create a CV for an applicant who has none yet?
  - id: ApplicantCv_DeleteCv
    intent: Delete an applicant's CV
    question: How do I remove a candidate's CV from their profile?
  phrasing_ops: 4
  slug: keba-applicantcv-api
- baseURL: https://api.keba.com
  baseurl_source: declared
  description: The ApplicantDocument API from KEBA, for applicantdocument.
  name: KEBA Applicant Document API
  phrasing_intents:
  - id: ApplicantDocument_GetDocument
    intent: Get an applicant document
    question: Can I fetch a CV document for an applicant?
  - id: ApplicantDocument_PostDocument
    intent: Update an applicant document
    question: Can I change the name or type of an existing applicant document?
  - id: ApplicantDocument_DeleteDocument
    intent: Delete an applicant document
    question: Can I remove a document from an applicant's profile?
  - id: ApplicantDocument_PutDocument
    intent: Create an applicant document
    question: How do I upload a new CV document for an applicant?
  phrasing_ops: 4
  slug: keba-applicantdocument-api
- baseURL: https://api.keba.com
  baseurl_source: declared
  description: The ApplicantDocuments API from KEBA, for applicantdocuments.
  name: KEBA Applicant Documents API
  phrasing_intents:
  - id: ApplicantDocuments_GetDocuments
    intent: List an applicant's documents
    question: What documents have been uploaded for a particular applicant?
  phrasing_ops: 1
  slug: keba-applicantdocuments-api
- baseURL: https://api.keba.com
  baseurl_source: declared
  description: The ApplicantEducation API from KEBA, for applicanteducation.
  name: KEBA Applicant Education API
  phrasing_intents:
  - id: ApplicantEducation_GetApplicantEducation
    intent: Get an applicant's education
    question: What degree and school did a candidate list on their application?
  - id: ApplicantEducation_PostApplicantEducation
    intent: Update an applicant's education
    question: How do I correct the end date on an applicant's education?
  - id: ApplicantEducation_DeleteApplicantEducation
    intent: Delete an applicant's education
    question: Can I remove an education entry from an applicant's record?
  - id: ApplicantEducation_PutApplicantEducation
    intent: Add education to an applicant
    question: How do I add a university degree to an applicant's profile?
  phrasing_ops: 4
  slug: keba-applicanteducation-api
- baseURL: https://api.keba.com
  baseurl_source: declared
  description: The ApplicantEducations API from KEBA, for applicanteducations.
  name: KEBA Applicant Educations API
  phrasing_intents:
  - id: ApplicantEducations_GetApplicantEducations
    intent: List an applicant's education history
    question: What degrees and schools has a candidate listed?
  phrasing_ops: 1
  slug: keba-applicanteducations-api
- baseURL: https://api.keba.com
  baseurl_source: declared
  description: The ApplicantEuropeanCv API from KEBA, for applicanteuropeancv.
  name: KEBA Applicant European Cv API
  phrasing_intents:
  - id: ApplicantEuropeanCv_GetEuropeanCv
    intent: Generate an applicant's European CV
    question: How do I generate the European CV for an applicant?
  phrasing_ops: 1
  slug: keba-applicanteuropeancv-api
- baseURL: https://api.keba.com
  baseurl_source: declared
  description: The ApplicantExperience API from KEBA, for applicantexperience.
  name: KEBA Applicant Experience API
  phrasing_intents:
  - id: ApplicantExperience_GetApplicantExperience
    intent: Get one applicant work experience
    question: How do I read a single work experience record from a candidate's profile?
  - id: ApplicantExperience_PostApplicantExperience
    intent: Update an existing applicant work experience
    question: Can I edit an existing work history item on a candidate's profile?
  - id: ApplicantExperience_DeleteApplicantExperience
    intent: Delete an applicant work experience
    question: How do I remove a job from a candidate's work history?
  - id: ApplicantExperience_PutApplicantExperience
    intent: Add a new work experience to an applicant
    question: How do I add a new job to a candidate's work history?
  phrasing_ops: 4
  slug: keba-applicantexperience-api
- baseURL: https://api.keba.com
  baseurl_source: declared
  description: The ApplicantExperiences API from KEBA, for applicantexperiences.
  name: KEBA Applicant Experiences API
  phrasing_intents:
  - id: ApplicantExperiences_GetApplicantExperiences
    intent: List an applicant's work experiences
    question: What work experience has a candidate listed?
  phrasing_ops: 1
  slug: keba-applicantexperiences-api
- baseURL: https://api.keba.com
  baseurl_source: declared
  description: The ApplicantExternalId API from KEBA, for applicantexternalid.
  name: KEBA Applicant External ID API
  phrasing_intents:
  - id: ApplicantExternalId_GetApplicants
    intent: Find an applicant by external ID
    question: How do I look up an applicant using an external ID from our HR system?
  phrasing_ops: 1
  slug: keba-applicantexternalid-api
- baseURL: https://api.keba.com
  baseurl_source: declared
  description: The ApplicantGlobalId API from KEBA, for applicantglobalid.
  name: KEBA Applicant Global ID API
  phrasing_intents:
  - id: ApplicantGlobalId_GetApplicants
    intent: Look up an applicant by global ID
    question: How do I find an applicant using their global ID?
  phrasing_ops: 1
  slug: keba-applicantglobalid-api
- baseURL: https://api.keba.com
  baseurl_source: declared
  description: The ApplicantHistory API from KEBA, for applicanthistory.
  name: KEBA Applicant History API
  phrasing_intents:
  - id: ApplicantHistory_PutApplicantHistory
    intent: Add a history note for an applicant
    question: How do I log a note against an applicant's file?
  phrasing_ops: 1
  slug: keba-applicanthistory-api
- baseURL: https://api.keba.com
  baseurl_source: declared
  description: The ApplicantImportantInfo API from KEBA, for applicantimportantinfo.
  name: KEBA Applicant Important Info API
  phrasing_intents:
  - id: ApplicantImportantInfo_GetImportantInfo
    intent: Get an applicant's important info
    question: What important information is stored for a candidate?
  - id: ApplicantImportantInfo_PostImportantInfo
    intent: Set an applicant's important info
    question: How do I set the important information on a candidate?
  - id: ApplicantImportantInfo_DeleteImportantInfo
    intent: Clear an applicant's important info
    question: How do I clear the important information on a candidate?
  phrasing_ops: 3
  slug: keba-applicantimportantinfo-api
- baseURL: https://api.keba.com
  baseurl_source: declared
  description: The ApplicantKnowledge API from KEBA, for applicantknowledge.
  name: KEBA Applicant Knowledge API
  phrasing_intents:
  - id: ApplicantKnowledge_GetKnowledge
    intent: Get an applicant's knowledge
    question: What level does a candidate have in a given skill?
  - id: ApplicantKnowledge_PutKnowledge
    intent: Set an applicant's knowledge level (PUT)
    question: How do I set a candidate's skill level with a PUT request?
  - id: ApplicantKnowledge_PostKnowledge
    intent: Set an applicant's knowledge level (POST)
    question: Can I POST an applicant's skill level instead of PUT?
  - id: ApplicantKnowledge_DeleteKnowledge
    intent: Clear an applicant's knowledge
    question: How do I remove a skill from a candidate?
  phrasing_ops: 4
  slug: keba-applicantknowledge-api
- baseURL: https://api.keba.com
  baseurl_source: declared
  description: The ApplicantKnowledges API from KEBA, for applicantknowledges.
  name: KEBA Applicant Knowledges API
  phrasing_intents:
  - id: ApplicantKnowledges_GetKnowledges
    intent: List an applicant's knowledges
    question: What languages and skills does a candidate have?
  - id: ApplicantKnowledges_PutKnowledges
    intent: Set the knowledge profile of an applicant
    question: Can I update an applicant's skills using a PUT request?
  - id: ApplicantKnowledges_PostKnowledges
    intent: Add or update an applicant's skills
    question: Can I add a new skill to an applicant's profile with a POST?
  - id: ApplicantKnowledges_DeleteKnowledges
    intent: Clear an applicant's knowledges
    question: How do I wipe all skills and languages from a candidate?
  phrasing_ops: 4
  slug: keba-applicantknowledges-api
- baseURL: https://api.keba.com
  baseurl_source: declared
  description: The ApplicantLanguage API from KEBA, for applicantlanguage.
  name: KEBA Applicant Language API
  phrasing_intents:
  - id: ApplicantLanguage_GetApplicantLanguage
    intent: Get an applicant's language skill
    question: What level does a candidate have in a particular language?
  - id: ApplicantLanguage_PostApplicantLanguage
    intent: Update an applicant's language skill
    question: How do I change the level of a language skill on an applicant?
  - id: ApplicantLanguage_DeleteApplicantLanguage
    intent: Delete an applicant's language skill
    question: Can I remove a language skill from an applicant?
  - id: ApplicantLanguage_PutApplicantLanguage
    intent: Add a language skill to an applicant
    question: How do I add a new language skill to an applicant?
  phrasing_ops: 4
  slug: keba-applicantlanguage-api
- baseURL: https://api.keba.com
  baseurl_source: declared
  description: The ApplicantLanguages API from KEBA, for applicantlanguages.
  name: KEBA Applicant Languages API
  phrasing_intents:
  - id: ApplicantLanguages_GetLanguages
    intent: List an applicant's language skills
    question: What languages does a particular applicant speak?
  phrasing_ops: 1
  slug: keba-applicantlanguages-api
- baseURL: https://api.keba.com
  baseurl_source: declared
  description: The ApplicantLinkedIn API from KEBA, for applicantlinkedin.
  name: KEBA Applicant Linked In API
  phrasing_intents:
  - id: ApplicantLinkedIn_PostLinkedInProfile
    intent: Link an applicant to a LinkedIn profile
    question: How do I link a candidate's LinkedIn profile to their applicant record?
  - id: ApplicantLinkedIn_DeleteLinkedInProfile
    intent: Unlink an applicant from a LinkedIn profile
    question: How do I unlink a candidate's LinkedIn profile from their applicant record?
  phrasing_ops: 2
  slug: keba-applicantlinkedin-api
- baseURL: https://api.keba.com
  baseurl_source: declared
  description: The ApplicantPhoto API from KEBA, for applicantphoto.
  name: KEBA Applicant Photo API
  phrasing_intents:
  - id: ApplicantPhoto_GetPhoto
    intent: Get an applicant's photo
    question: How do I download a candidate's profile photo?
  - id: ApplicantPhoto_PutPhoto
    intent: Replace an applicant's photo
    question: Can I overwrite a candidate's profile photo with a new image?
  - id: ApplicantPhoto_PostPhoto
    intent: Upload an applicant's photo
    question: How do I upload a new profile photo for a candidate?
  - id: ApplicantPhoto_DeletePhoto
    intent: Remove an applicant's photo
    question: How do I remove a candidate's profile photo?
  phrasing_ops: 4
  slug: keba-applicantphoto-api
- baseURL: https://api.keba.com
  baseurl_source: declared
  description: The ApplicantPolicies API from KEBA, for applicantpolicies.
  name: KEBA Applicant Policies API
  phrasing_intents:
  - id: ApplicantPolicies_GetApplicantPolicies
    intent: List an applicant's current policies
    question: Which background checks and consent forms does one applicant currently have on file?
  - id: ApplicantPolicies_PutApplicantPolicy
    intent: Accept or revoke an applicant's policy
    question: How do I record that an applicant accepted a policy?
  phrasing_ops: 2
  slug: keba-applicantpolicies-api
- baseURL: https://api.keba.com
  baseurl_source: declared
  description: The ApplicantPublication API from KEBA, for applicantpublication.
  name: KEBA Applicant Publication API
  phrasing_intents:
  - id: ApplicantPublication_GetApplicantPublication
    intent: Get an applicant's publication
    question: How do I read the details of one applicant's publication?
  - id: ApplicantPublication_PostApplicantPublication
    intent: Update an applicant's publication
    question: Can I rename or retag an applicant's publication?
  - id: ApplicantPublication_DeleteApplicantPublication
    intent: Delete an applicant's publication
    question: How do I remove an applicant's publication?
  - id: ApplicantPublication_PutApplicantPublication
    intent: Publish an applicant
    question: How do I publish an applicant's profile for recruiters?
  phrasing_ops: 4
  slug: keba-applicantpublication-api
- baseURL: https://api.keba.com
  baseurl_source: declared
  description: The ApplicantPublications API from KEBA, for applicantpublications.
  name: KEBA Applicant Publications API
  phrasing_intents:
  - id: ApplicantPublications_GetPublications
    intent: List an applicant's publications
    question: What publications has a particular applicant posted?
  phrasing_ops: 1
  slug: keba-applicantpublications-api
- baseURL: https://api.keba.com
  baseurl_source: declared
  description: The Applicants API from KEBA, for applicants.
  name: KEBA Applicants API
  phrasing_intents:
  - id: Applicants_GetApplicantsByEmail
    intent: Find applicants by email
    question: Can I find the applicant profile for a given email address?
  - id: Applicants_GetApplicantsByCustomField
    intent: Find applicants by custom field value
    question: Can I find applicants who have a certain value in a custom field?
  phrasing_ops: 2
  slug: keba-applicants-api
- baseURL: https://api.keba.com
  baseurl_source: declared
  description: The ApplicantSetPassword API from KEBA, for applicantsetpassword.
  name: KEBA Applicant Set Password API
  phrasing_intents:
  - id: ApplicantSetPassword_PostSendPasswordEmail
    intent: Send a reset password email to an applicant
    question: How do I send a password reset email to an applicant?
  - id: ApplicantSetPassword_PostResetPassword
    intent: Set an applicant's password to a new value
    question: How do I set a new password for an applicant?
  - id: ApplicantSetPassword_PostSetPassword
    intent: Set an applicant's password with the old password
    question: Can I change an applicant's password only if I know their old password?
  - id: ApplicantSetPassword_PostSetPasswordAfterRequest
    intent: Set an applicant's password from a reset code
    question: How do I set a new password using the code from a reset email?
  - id: ApplicantSetPassword_GetLogOnToken
    intent: Generate a log-on token for an applicant
    question: How do I get a log-on token for an applicant?
  phrasing_ops: 5
  slug: keba-applicantsetpassword-api
- baseURL: https://api.keba.com
  baseurl_source: declared
  description: The ApplicantVideoInterview API from KEBA, for applicantvideointerview.
  name: KEBA Applicant Video Interview API
  phrasing_intents:
  - id: ApplicantVideoInterview_VideoInterviews
    intent: List an applicant's video interviews
    question: Which video interviews have been recorded for a candidate?
  - id: putApiApplicantByApplicantIdVideoInterviews
    intent: Create a video interview for an applicant
    question: How do I record a video interview for a candidate?
  phrasing_ops: 2
  slug: keba-applicantvideointerview-api
- baseURL: https://api.keba.com
  baseurl_source: declared
  description: The ApplicantXing API from KEBA, for applicantxing.
  name: KEBA Applicant Xing API
  phrasing_intents:
  - id: ApplicantXing_PostXingProfile
    intent: Link an applicant to a Xing profile
    question: How do I connect a candidate's profile to their Xing account?
  - id: ApplicantXing_DeleteXingProfile
    intent: Unlink an applicant from a Xing profile
    question: How do I disconnect a candidate's Xing profile from their application?
  phrasing_ops: 2
  slug: keba-applicantxing-api
- baseURL: https://api.keba.com
  baseurl_source: declared
  description: The Application API from KEBA, for application.
  name: KEBA Application API
  phrasing_intents:
  - id: Application_PutCreateApplication
    intent: Apply an applicant to a job
    question: How do I submit an applicant's application to a job and send them an email?
  - id: Application_PostSendCreationMessage
    intent: Notify the recruiter of a new application
    question: Can I alert the recruiter when an application is submitted?
  - id: Application_PostUpdateApplication
    intent: Update an existing application
    question: Can I add a note or change the activity on an application that already exists?
  - id: Application_PostFinalizeCuteAssessment
    intent: Download a cut-e assessment report
    question: How do I download the cut-e assessment report for an applicant?
  phrasing_ops: 4
  slug: keba-application-api
- baseURL: https://api.keba.com
  baseurl_source: declared
  description: The Applications API from KEBA, for applications.
  name: KEBA Applications API
  phrasing_intents:
  - id: Applications_GetApplications
    intent: Get one applicant's applications
    question: What applications has a particular applicant submitted?
  phrasing_ops: 1
  slug: keba-applications-api
- baseURL: https://api.keba.com
  baseurl_source: declared
  description: The ApplicationsSearch API from KEBA, for applicationssearch.
  name: KEBA Applications Search API
  phrasing_intents:
  - id: ApplicationsSearch_FindApplicationsByReferrer
    intent: List applications from a referrer
    question: Which applications were submitted through a particular referrer?
  - id: ApplicationsSearch_FindApplicationsByJob
    intent: List open applications for a job
    question: What open applications have been submitted for a job?
  phrasing_ops: 2
  slug: keba-applicationssearch-api
- baseURL: https://api.keba.com
  baseurl_source: declared
  description: The ApplyWitheRecruiter API from KEBA, for applywitherecruiter.
  name: KEBA Apply Withe Recruiter API
  phrasing_intents:
  - id: ApplyWitheRecruiter_GetIntegration
    intent: Get an Apply Withe integration
    question: What does a given Apply Withe integration look like?
  - id: ApplyWitheRecruiter_ApplyWitheRecruiter
    intent: Apply a candidate to a vacancy via Apply Withe
    question: How do I submit a candidate application to a vacancy through Apply Withe?
  phrasing_ops: 2
  slug: keba-applywitherecruiter-api
- baseURL: https://api.keba.com
  baseurl_source: declared
  description: The Atsi API from KEBA, for atsi.
  name: KEBA Atsi API
  phrasing_intents:
  - id: Atsi_JobDetailService
    intent: Get a job's details for ATSi
    question: What does a job look like when it's sent to ATSi?
  - id: Atsi_Apply
    intent: Apply a candidate to a job through ATSi
    question: How do I submit a candidate's application to a job using ATSi?
  phrasing_ops: 2
  slug: keba-atsi-api
- baseURL: https://api.keba.com
  baseurl_source: declared
  description: The Auth API from KEBA, for auth.
  name: KEBA Auth API
  phrasing_intents:
  - id: Auth_PostApiKey
    intent: Exchange a consumer ID and secret for a token
    question: How do I get an authentication token for the eRecruiter API?
  phrasing_ops: 1
  slug: keba-auth-api
- baseURL: https://api.keba.com
  baseurl_source: declared
  description: The CammioVideoInterview API from KEBA, for cammiovideointerview.
  name: KEBA Cammio Video Interview API
  phrasing_intents:
  - id: CammioVideoInterview_ProcessResult
    intent: Complete a video interview from Cammio
    question: How does Cammio notify eRecruiter that a video interview is done?
  phrasing_ops: 1
  slug: keba-cammiovideointerview-api
- baseURL: https://api.keba.com
  baseurl_source: declared
  description: The CompanySynchronize API from KEBA, for companysynchronize.
  name: KEBA Company Synchronize API
  phrasing_intents:
  - id: CompanySynchronize_PutCreateOrUpdateCompanies
    intent: Create, update or delete company records
    question: How do I import or update company records for my account?
  phrasing_ops: 1
  slug: keba-companysynchronize-api
- baseURL: https://api.keba.com
  baseurl_source: declared
  description: The CvParser API from KEBA, for cvparser.
  name: KEBA Cv Parser API
  phrasing_intents:
  - id: CvParser_PostParseCv
    intent: Parse a CV and extract personal details
    question: How do I extract personal information from an applicant's CV?
  phrasing_ops: 1
  slug: keba-cvparser-api
- baseURL: https://api.keba.com
  baseurl_source: declared
  description: The Feedback API from KEBA, for feedback.
  name: KEBA Feedback API
  phrasing_intents:
  - id: Feedback_PutFeedback
    intent: Submit user feedback
    question: How do I send feedback from a candidate's portal?
  phrasing_ops: 1
  slug: keba-feedback-api
- baseURL: https://api.keba.com
  baseurl_source: declared
  description: The Feeds API from KEBA, for feeds.
  name: KEBA Feeds API
  phrasing_intents:
  - id: Feeds_GetLiquidDesign
    intent: Build a Liquid Design feed for a portal
    question: How do I get a Liquid Design feed for a portal?
  - id: Feeds_GetHogastByMandator
    intent: Build a HOGASTjobs feed for one mandator
    question: How do I get the HOGASTjobs feed for a single mandator?
  - id: Feeds_GetHogastAllMandators
    intent: Build a HOGASTjobs feed for all mandators
    question: Can I generate one HOGASTjobs feed covering every mandator?
  - id: Feeds_GetJobsAtByMandator
    intent: Build a jobs.at feed for a portal
    question: How do I get a jobs.at feed for a portal?
  - id: Feeds_GetJobsAtAllMandators
    intent: Build a jobs.at feed for all mandators
    question: How do I generate a jobs.at feed for all mandators?
  - id: Feeds_GetIndeedByMandator
    intent: Build an Indeed XML feed for a portal
    question: How do I get an Indeed XML feed for a portal?
  phrasing_ops: 6
  slug: keba-feeds-api
- baseURL: https://api.keba.com
  baseurl_source: declared
  description: The Indeed API from KEBA, for indeed.
  name: KEBA Indeed API
  phrasing_intents:
  - id: Indeed_ApplyWithIndeed
    intent: Apply a candidate to a job via Indeed
    question: How do I submit a candidate to a job using Indeed's apply-with-Indeed feature?
  phrasing_ops: 1
  slug: keba-indeed-api
- baseURL: https://api.keba.com
  baseurl_source: declared
  description: The Job API from KEBA, for job.
  name: KEBA Job API
  phrasing_intents:
  - id: Job_GetJob
    intent: Get a job by ID
    question: How do I look up a job posting by its ID?
  - id: Job_CreateJob
    intent: Create a job posting
    question: How do I add a new job opening to the careers site?
  phrasing_ops: 2
  slug: keba-job-api
- baseURL: https://api.keba.com
  baseurl_source: declared
  description: The JobSalaryImage API from KEBA, for jobsalaryimage.
  name: KEBA Job Salary Image API
  phrasing_intents:
  - id: JobSalaryImage_GetSalaryImage
    intent: Create a salary graphic for a job
    question: How do I generate a salary graphic for a job?
  phrasing_ops: 1
  slug: keba-jobsalaryimage-api
- baseURL: https://api.keba.com
  baseurl_source: declared
  description: The KarriereOneClick API from KEBA, for karriereoneclick.
  name: KEBA Karriere One Click API
  phrasing_intents:
  - id: KarriereOneClick_ApplyWithKarriere
    intent: Apply to a job with KarriereOneClick
    question: How do I apply to a job using the KarriereOneClick integration?
  phrasing_ops: 1
  slug: keba-karriereoneclick-api
- baseURL: https://api.keba.com
  baseurl_source: declared
  description: The Mailer API from KEBA, for mailer.
  name: KEBA Mailer API
  phrasing_intents:
  - id: Mailer_SendRegistrationMail
    intent: Send a registration confirmation email
    question: How do I confirm a candidate's registration with an email?
  - id: Mailer_SendApplicationMail
    intent: Send an application confirmation email
    question: How do I confirm an application submission with an email?
  - id: Mailer_SendDoubleOptInMail
    intent: Send a double-opt-in email
    question: How do I send a double-opt-in email to a candidate?
  phrasing_ops: 3
  slug: keba-mailer-api
- baseURL: https://api.keba.com
  baseurl_source: declared
  description: The Mandator API from KEBA, for mandator.
  name: KEBA Mandator API
  phrasing_intents:
  - id: Mandator_GetMandator
    intent: Get the current mandator
    question: What information is stored about the mandator I'm logged in as?
  - id: Mandator_PutCreateMandator
    intent: Create a new mandator
    question: How do I create a new mandator account?
  - id: getApiMandatorByMandatorId
    intent: Get a mandator by ID
    question: How do I look up one mandator's details by its ID?
  - id: Mandator_PostUpdateMandator
    intent: Update an existing mandator
    question: Can I rename an existing mandator?
  - id: Mandator_DeleteMandator
    intent: Delete a mandator
    question: How do I delete a mandator account?
  - id: Mandator_GetKnowledgeTree
    intent: Get the mandator knowledge tree
    question: What knowledge tree does my mandator have?
  phrasing_ops: 6
  slug: keba-mandator-api
- baseURL: https://api.keba.com
  baseurl_source: declared
  description: The Mandators API from KEBA, for mandators.
  name: KEBA Mandators API
  phrasing_intents:
  - id: Mandators_GetMandators
    intent: List recruitment mandators
    question: Which recruitment agencies are set up in eRecruiter?
  phrasing_ops: 1
  slug: keba-mandators-api
- baseURL: https://api.keba.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Ping API from KEBA, for ping.
  name: KEBA Ping API
  phrasing_intents:
  - id: Ping_GetPing
    intent: Check that the API is up and authenticated
    question: Is the API up and running, and is my authentication working?
  - id: Ping_PostPing
    intent: Ping the API with a POST request
    question: Can I ping the API with a POST instead of a GET?
  phrasing_ops: 2
  slug: keba-ping-api
- baseURL: https://api.keba.com
  baseurl_source: declared
  description: The Policies API from KEBA, for policies.
  name: KEBA Policies API
  phrasing_intents:
  - id: Policies_GetPolicies
    intent: List recruitment policies
    question: What recruitment policies are available for a portal?
  - id: Policies_GetPolicy
    intent: Get a recruitment policy
    question: How do I read one recruitment policy by ID?
  phrasing_ops: 2
  slug: keba-policies-api
- baseURL: https://api.keba.com
  baseurl_source: declared
  description: The PublishedJob API from KEBA, for publishedjob.
  name: KEBA Published Job API
  phrasing_intents:
  - id: PublishedJob_GetJob
    intent: Get a published job
    question: How do I get the published job details for a job ID?
  phrasing_ops: 1
  slug: keba-publishedjob-api
- baseURL: https://api.keba.com
  baseurl_source: declared
  description: The PublishedJobs API from KEBA, for publishedjobs.
  name: KEBA Published Jobs API
  phrasing_intents:
  - id: PublishedJobs_GetPublishedJobs
    intent: List published jobs on a portal
    question: Which jobs are published on the applicant portal?
  phrasing_ops: 1
  slug: keba-publishedjobs-api
- baseURL: https://api.keba.com
  baseurl_source: declared
  description: The Questionnaire API from KEBA, for questionnaire.
  name: KEBA Questionnaire API
  phrasing_intents:
  - id: Questionnaire_GetByJobId
    intent: Get the questionnaire for a job
    question: What questions are asked of candidates applying for a job?
  - id: Questionnaire_GetByQuestionnaireId
    intent: Get a questionnaire by ID
    question: Can I fetch a questionnaire by its ID?
  phrasing_ops: 2
  slug: keba-questionnaire-api
- baseURL: https://api.keba.com
  baseurl_source: declared
  description: The User API from KEBA, for user.
  name: KEBA User API
  phrasing_intents:
  - id: User_GetUser
    intent: Get a user
    question: How do I look up a single user by ID?
  - id: User_PostUpdateUser
    intent: Update a user
    question: How do I change a user's name?
  - id: User_DeleteUser
    intent: Delete a user
    question: How do I delete a user?
  - id: User_PutCreateUser
    intent: Create a user
    question: How do I create a new user for my mandator?
  - id: User_DeleteMergeUser
    intent: Delete a user and merge its data
    question: How do I delete a user but keep their data?
  phrasing_ops: 5
  slug: keba-user-api
- baseURL: https://api.keba.com
  baseurl_source: declared
  description: The Users API from KEBA, for users.
  name: KEBA Users API
  phrasing_intents:
  - id: Users_GetUsers
    intent: List users of the current mandator
    question: Who are the users in my current eRecruiter mandator?
  phrasing_ops: 1
  slug: keba-users-api
- baseURL: https://api.keba.com
  baseurl_source: declared
  description: The Validation API from KEBA, for validation.
  name: KEBA Validation API
  phrasing_intents:
  - id: Validation_ValidatePassword
    intent: Check a password against the portal policy
    question: Is this password strong enough for the applicant portal?
  phrasing_ops: 1
  slug: keba-validation-api
artifact_total: 72
common:
- group: other
  href: https://artifacts.apis.io/keba/capabilities/keba-capability-edges.yml
  title: KEBA Business Capability Map
  type: CapabilityMap
  url: capabilities/keba-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/keba/well-known/keba-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/keba-security.txt
- group: auth
  href: https://artifacts.apis.io/keba/well-known/keba-keba-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/keba-keba-security.txt
- group: agent
  href: https://artifacts.apis.io/keba/well-known/keba-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/keba-well-known.yml
- group: other
  href: https://artifacts.apis.io/keba/hosts/keba-hosts.yml
  title: ''
  type: Hosts
  url: hosts/keba-hosts.yml
- group: other
  href: https://artifacts.apis.io/keba/vendors/keba-vendors.yml
  title: ''
  type: Vendors
  url: vendors/keba-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.keba.com/en/banking-automation/why-keba/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.keba.com/en/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.keba.com/de/corporate/newsroom/news/aktuelles
- group: start
  title: ''
  type: Login
  url: https://jobs.keba.com/Login/33?culture=de
- group: docs
  title: ''
  type: APIReference
  url: https://api.keba.com/swagger
- group: auth
  href: https://artifacts.apis.io/keba/security/keba-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/keba-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/keba/security/keba-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/keba-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://keba.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.keba.com/en/home
- group: operate
  title: ''
  type: Support
  url: https://www.keba.com/en/corporate/contact/sales-service-network/customer-service
- group: company
  title: ''
  type: Blog
  url: https://www.keba.com/en/corporate/newsroom/calender-of-events/events
coverage:
  detail: Swagger UI page renders via JavaScript and does not expose a raw OpenAPI spec.
  evidence:
  - status: 200
    url: https://api.keba.com/swagger
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-28'
description: KEBA provides innovative automation solutions across industrial automation, banking, public services, and energy sectors. Their portfolio includes control panels, HMI interfaces, servo controllers, motors, safety technology, and digital services such as AI assistants and e‑charging solutions. The company focuses on integrating hardware and software to enable efficient, secure, and intelligent automation for factories, ATMs, parcel lockers, and more.
image: https://a.storyblok.com/f/keba/downloads/industrial-automation/29_KEBA-Gebaeude_ZOOM.jpg/m/1200x0
layout: provider
modified: '2026-10-28'
name: KEBA
nav: Providers
network: true
overview: 'KEBA publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 65 APIs, including Account API, Account Custom Field API, Agnostic Applicants API, and 62 more. Tagged areas include Company, Automation, Industrial, and Energy.


  The KEBA catalog on APIs.io includes 1 Spectral governance ruleset.


  KEBA''s developer surface includes API reference, documentation, support, engineering blog, and 13 more developer resources.'
random_paper: 3
rate_limits:
- limit_count: 0
  name: KEBA Rate Limits
  slug: keba-rate-limits
rules:
- authorship: generated
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: KEBA API Rules
  rule_count: 6
  severity_counts:
    error: 5
    hint: 0
    info: 1
    warn: 0
  slug: keba-rules
score:
  band: thin
  composite: 29.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.47
      facet: regulatory
      mean: 13.2
      score: 16.3
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 27.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.47
  coverage:
    artifact_dirs: 30
    catalog_earned: 30.8
    catalog_earned_first_party: 0.0
    catalog_gap: 84.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 15.9
    contract_quality: 39.2
    developer_ergonomics: 23.3
    discoverability: 60.7
    operational_transparency: 9.5
  previous_composite: 29.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 64
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/keba/keba-2026-11-03T134340.png
security:
- kind: authentication
  name: KEBA Authentication
  slug: keba-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: KEBA Domain Security
  slug: keba-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: KEBA Vulnerability Disclosure
  slug: keba-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: get-applicant
  slug: keba-get-applicant
  url: https://artifacts.apis.io/keba/skills/keba-get-applicant.md
slug: keba
tags:
- Company
- Automation
- Industrial
- Energy
website: https://keba.com/
---
