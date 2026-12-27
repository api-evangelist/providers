---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 47
  human_in_the_loop: 0
  name: Checkr Agentic Access
  operation_count: 121
  slug: checkr-agentic-access
  summary_line: 121 operations · 47 acting
api_count: 1
apis:
- baseURL: https://api.checkr.com/v1
  baseurl_source: declared
  description: Account and user metadata.
  name: Checkr Account API
  phrasing_intents:
  - id: account
    intent: Get my partner account details
    question: Which partner account is my API key authenticated as?
  - id: createAccount
    intent: Create a partner account
    question: How do I create a new partner account through the API?
  phrasing_ops: 2
  slug: checkr-account-api
- baseURL: https://api.checkr.com/v1
  baseurl_source: declared
  description: FCRA adverse action workflows against a report.
  name: Checkr Adverse Actions API
  phrasing_intents:
  - id: getAdverseAction
    intent: Get an adverse action
    question: What are the details of an adverse action I already sent?
  - id: cancelAdverseAction
    intent: Cancel an adverse action
    question: How do I cancel an adverse action I sent by mistake?
  - id: createAdverseAction
    intent: Send an adverse action
    question: How do I send an adverse action to a candidate?
  phrasing_ops: 3
  slug: checkr-adverse-actions-api
- baseURL: https://api.checkr.com/v1
  baseurl_source: declared
  description: Candidate records that background checks are run against.
  name: Checkr Candidates API
  phrasing_intents:
  - id: createCandidate
    intent: Create a background check candidate
    question: How do I add a new candidate for a background check?
  - id: listOfCandidates
    intent: List background check candidates
    question: How do I find candidates who have been adjudicated in a background check?
  - id: updateCandidate
    intent: Update a background check candidate
    question: Can I change a candidate's phone number or address after creating them?
  - id: getCandidate
    intent: Retrieve a background check candidate
    question: How do I look up one candidate's background check details?
  - id: deleteCandidate
    intent: Request removal of a candidate's PII
    question: How do I erase a candidate's personal data from Checkr?
  phrasing_ops: 5
  slug: checkr-candidates-api
- baseURL: https://api.checkr.com/v1
  baseurl_source: declared
  description: Ongoing monitoring for new records.
  name: Checkr Continuous Checks API
  phrasing_intents:
  - id: createContinuousCheck
    intent: Start a continuous check for a candidate
    question: How do I start a continuous background check for a candidate?
  - id: listOfContinuousChecks
    intent: List a candidate's continuous checks
    question: Which continuous checks are running for a candidate?
  - id: getContinuousCheck
    intent: Get a continuous check
    question: What type and status does a continuous check have?
  - id: postContinuousCheck
    intent: Update a continuous check's work locations
    question: Can I change the work locations on an existing continuous check?
  - id: cancelContinuousCheck
    intent: Cancel a continuous check
    question: How do I stop a continuous background check?
  phrasing_ops: 5
  slug: checkr-continuous-checks-api
- baseURL: https://api.checkr.com/v1
  baseurl_source: declared
  description: Files attached to a candidate.
  name: Checkr Documents API
  phrasing_intents:
  - id: getCandidateDocuments
    intent: List a candidate's documents
    question: What documents has a candidate uploaded for their background check?
  - id: uploadDocument
    intent: Upload a candidate document
    question: How do I upload a copy of a candidate's driver's license?
  - id: getDocument
    intent: Retrieve a document
    question: How do I get the details of a candidate document?
  phrasing_ops: 3
  slug: checkr-documents-api
- baseURL: https://api.checkr.com/v1
  baseurl_source: declared
  description: State/locale definitions scoping pricing and compliance.
  name: Checkr Geos API
  phrasing_intents:
  - id: createGeo
    intent: Create a geography
    question: How do I add a new state as a geography?
  - id: geosList
    intent: List geographies
    question: Which states and cities are configured as geographies?
  - id: getGeo
    intent: Get a geography
    question: What city is configured for a geography?
  - id: deleteGeo
    intent: Delete a geography
    question: How do I remove a geography?
  - id: updateGeo
    intent: Update a geography's city
    question: Can I change the city on an existing geography?
  phrasing_ops: 5
  slug: checkr-geos-api
- baseURL: https://api.checkr.com/v1
  baseurl_source: declared
  description: Hosted invitations for candidates to submit their own information.
  name: Checkr Invitations API
  phrasing_intents:
  - id: createInvitation
    intent: Send a background check invitation
    question: How do I invite a candidate to start a background check?
  - id: listOfInvitations
    intent: List background check invitations
    question: Which invitations have I sent to a candidate?
  - id: getInvitation
    intent: Get a background check invitation
    question: What is the status of a specific invitation?
  - id: cancelInvitation
    intent: Cancel a background check invitation
    question: How do I cancel an invitation I sent by mistake?
  phrasing_ops: 4
  slug: checkr-invitations-api
- baseURL: https://api.checkr.com/v1
  baseurl_source: declared
  description: Bundles of screenings and the programs that group them.
  name: Checkr Packages API
  phrasing_intents:
  - id: packagesList
    intent: List screening packages
    question: What screening packages are available?
  - id: getPackage
    intent: Retrieve a screening package
    question: How do I look up one package by ID?
  - id: deletePackage
    intent: Delete a screening package
    question: How do I delete a package?
  phrasing_ops: 3
  slug: checkr-packages-api
- baseURL: https://api.checkr.com/v1
  baseurl_source: declared
  description: The container aggregating a candidate's screenings and result.
  name: Checkr Reports API
  phrasing_intents:
  - id: createReport
    intent: Create a background check report
    question: How do I order a background check for a candidate?
  - id: updateReport
    intent: Update a background check report
    question: How do I change the package on an existing background check report?
  - id: getReport
    intent: Get a background check report
    question: What is the status of a background check report?
  - id: completeReport
    intent: Complete a background check report
    question: How do I cancel pending screenings on a background check report?
  phrasing_ops: 4
  slug: checkr-reports-api
- baseURL: https://api.checkr.com/v1
  baseurl_source: declared
  description: Recurring re-runs of a package for a candidate.
  name: Checkr Subscriptions API
  phrasing_intents:
  - id: createSubscription
    intent: Start a recurring background check subscription
    question: How do I set up a subscription that runs background checks on a recurring basis?
  - id: getSubscriptions
    intent: List recurring background check subscriptions
    question: Which candidates have recurring background check subscriptions?
  - id: getSubscription
    intent: Retrieve a recurring background check subscription
    question: What package and interval does a particular subscription use?
  - id: updateSubscription
    intent: Change a recurring background check subscription
    question: Can I change the package a subscription runs?
  - id: cancelSubscription
    intent: Cancel a recurring background check subscription
    question: How do I stop a subscription from running recurring checks?
  phrasing_ops: 5
  slug: checkr-subscriptions-api
- baseURL: https://api.checkr.com/v1
  baseurl_source: declared
  description: Education and employment verification screenings.
  name: Checkr Verifications API
  phrasing_intents:
  - id: verificationsListByReport
    intent: List verifications for a report
    question: Which verifications exist for a background check report?
  - id: getVerification
    intent: Retrieve a verification
    question: What details are in a single verification?
  phrasing_ops: 2
  slug: checkr-verifications-api
- baseURL: https://api.checkr.com/v1
  baseurl_source: declared
  description: Event notification subscriptions.
  name: Checkr Webhooks API
  phrasing_intents:
  - id: createWebhook
    intent: Register a webhook URL
    question: How do I get Checkr to send events to my server?
  - id: webhooksList
    intent: List webhooks
    question: Which webhooks are registered on my account?
  - id: getWebhook
    intent: Retrieve a webhook
    question: How do I look up one webhook by ID?
  - id: deleteWebhook
    intent: Delete a webhook
    question: How do I stop a webhook from sending events?
  phrasing_ops: 4
  slug: checkr-webhooks-api
- baseURL: https://api.checkr.com/v1
  baseurl_source: declared
  description: Adverse Items are items selected from a returned report that may be used to initiate Adverse Action for a Candidate.
  name: Checkr Adverse Items API
  phrasing_intents:
  - id: adverseItemsByReport
    intent: List adverse items on a report
    question: What adverse items are on a report that is still in consideration?
  phrasing_ops: 1
  slug: checkr-adverse-items-api
- baseURL: https://api.checkr.com/v1
  baseurl_source: declared
  description: 'Use this endpoint to return the Assessments for Reports. <b>Note: </b>Listen to the `report.updated` webhook to determine when an Assessment has been applied to a report.'
  name: Checkr Assessments API
  phrasing_intents:
  - id: assessmentsByReport
    intent: List assessments on a report
    question: What assessments have been run on a background check report?
  phrasing_ops: 1
  slug: checkr-assessments-api
- baseURL: https://api.checkr.com/v1
  baseurl_source: declared
  description: The candidate postal address is the address Checkr will use to send postal mail to the candidate. Each candidate can be associated with only one postal address.
  name: Checkr Candidate Postal Address API
  phrasing_intents:
  - id: getCandidatePostalAddress
    intent: Get a candidate's postal address
    question: What address has a candidate listed on file?
  - id: createPostalAddress
    intent: Add a postal address for a candidate
    question: How do I add an address for a candidate?
  phrasing_ops: 2
  slug: checkr-candidate-postal-address-api
- baseURL: https://api.checkr.com/v1
  baseurl_source: declared
  description: 'Candidate Stories allows candidates with records the opportunity to share additional context about themselves and their background checks. Once submitted, these stories will be available to customers '
  name: Checkr Candidate Stories API
  phrasing_intents:
  - id: getCandidateStory
    intent: Get a candidate's story
    question: Can I read what a candidate wrote about a background check?
  - id: deleteCandidateStory
    intent: Delete a candidate story
    question: Can I delete a candidate's story?
  - id: createCandidateStory
    intent: Add a candidate story to a report
    question: How does a candidate share their side of a background check?
  phrasing_ops: 3
  slug: checkr-candidate-stories-api
- baseURL: https://api.checkr.com/v1
  baseurl_source: declared
  description: The Counties resource provides a list of all counties within the United States. Use the returned list to validate the counties submitted by your candidates during the [Self Disclosure](#operation/crea
  name: Checkr Counties API
  phrasing_intents:
  - id: getCounties
    intent: List counties in states
    question: Which counties are available for background checks in a state?
  phrasing_ops: 1
  slug: checkr-counties-api
- baseURL: https://api.checkr.com/v1
  baseurl_source: declared
  description: County Criminal records make up the majority of criminal records, and are therefore one of the most complete sources for both felony and misdemeanor records. These records are not reported to the fede
  name: Checkr County Criminal Search API
  phrasing_intents:
  - id: getCountyCriminalSearch
    intent: Get a county criminal search
    question: Has the county criminal search I requested finished?
  phrasing_ops: 1
  slug: checkr-county-criminal-search-api
- baseURL: https://api.checkr.com/v1
  baseurl_source: declared
  description: The driver licenses resource represents a single driver license for a candidate. Candidates may have one current driver license and may have any number of previous driver licenses.
  name: Checkr Driver Licenses API
  phrasing_intents:
  - id: createDriverLicense
    intent: Add a driver license to a candidate
    question: How do I add a driver license to a candidate's profile?
  - id: listOfDriverLicenses
    intent: List a candidate's driver licenses
    question: What driver licenses does a candidate have on file?
  - id: getDriverLicense
    intent: Retrieve one driver license
    question: Can I fetch a single driver license by its ID?
  - id: updateDriverLicense
    intent: Update a driver license
    question: Can I change the state or issued date on an existing driver license?
  - id: deleteDriverLicense
    intent: Delete a driver license
    question: How do I remove a driver license from a candidate?
  phrasing_ops: 5
  slug: checkr-driver-licenses-api
- baseURL: https://api.checkr.com/v1
  baseurl_source: declared
  description: A Drug & Alcohol Clearinghouse search provides information about a candidate's drug and alcohol violation history. The screening includes a query result of Driver Prohibited or Not Prohibited. Further
  name: Checkr Drug & Alcohol Clearinghouse Search API
  phrasing_intents:
  - id: getDrugAlcoholClearinghouseSearches
    intent: Get a drug and alcohol clearinghouse search
    question: How do I look up a DOT drug and alcohol clearinghouse search?
  phrasing_ops: 1
  slug: checkr-drug-alcohol-clearinghouse-search-api
- baseURL: https://api.checkr.com/v1
  baseurl_source: declared
  description: Use an Education Verification to verify a candidate’s education history, and highest degree achieved. For this screening, candidates are asked to supply their degree, major, school, and the state in w
  name: Checkr Education Verification API
  phrasing_intents:
  - id: getEducationVerification
    intent: Get an education verification
    question: How do I look up an education verification by ID?
  phrasing_ops: 1
  slug: checkr-education-verification-api
- baseURL: https://api.checkr.com/v1
  baseurl_source: declared
  description: The Employers resource includes all relevant employer information for the specified Candidate. Employer resources are tied to the specified candidate, and do not transfer to other employees within the
  name: Checkr Employers API
  phrasing_intents:
  - id: createEmployer
    intent: Add an employer to a candidate's history
    question: How do I add a past employer to a candidate's background check?
  - id: employersListByCandidate
    intent: List a candidate's employers
    question: Which employers has a candidate worked for?
  - id: employerDelete
    intent: Remove an employer from a candidate
    question: How do I take an employer off a candidate's background check?
  - id: getEmployer
    intent: Get one candidate's employer record
    question: When was a specific employer listed on a candidate's background check?
  phrasing_ops: 4
  slug: checkr-employers-api
- baseURL: https://api.checkr.com/v1
  baseurl_source: declared
  description: Use an Employment Verification to verify a candidate’s employment history for the last three employers, or the last seven years. For this screening, candidates are asked to supply their employment his
  name: Checkr Employment Verification API
  phrasing_intents:
  - id: getEmploymentVerification
    intent: Get an employment verification
    question: How do I look up an employment verification by ID?
  phrasing_ops: 1
  slug: checkr-employment-verification-api
- baseURL: https://api.checkr.com/v1
  baseurl_source: declared
  description: Searches databases for records of adverse actions against individuals and entities in the healthcare field. For more information, please see [FACIS](https://help.checkr.com/hc/en-us/articles/360001576
  name: Checkr FACIS Search API
  phrasing_intents:
  - id: getFacisSearch
    intent: Get a FACIS search result
    question: What did a FACIS search find for a candidate?
  phrasing_ops: 1
  slug: checkr-facis-search-api
- baseURL: https://api.checkr.com/v1
  baseurl_source: declared
  description: Searches the PACER database to identify Federal Civil records. Checkr conducts Federal District Searches to verify records identified by this search. For more information, please see [Federal Civil Di
  name: Checkr Federal Civil Search API
  phrasing_intents:
  - id: getFederalCivilSearch
    intent: Get a federal civil search
    question: Has a federal civil search I ordered come back yet?
  phrasing_ops: 1
  slug: checkr-federal-civil-search-api
- baseURL: https://api.checkr.com/v1
  baseurl_source: declared
  description: Searches the Federal Criminal record database and Federal District courts to return felony and misdemeanor records. (National, State, and County Criminal Searches do not return federal records.) For m
  name: Checkr Federal Criminal Search API
  phrasing_intents:
  - id: getFederalCriminalSearch
    intent: Get a federal criminal search
    question: What did the federal criminal search find for a candidate?
  phrasing_ops: 1
  slug: checkr-federal-criminal-search-api
- baseURL: https://api.checkr.com/v1
  baseurl_source: declared
  description: Searches Federal District Civil courts to verify felony and misdemeanor records identified by PACER For more information, please see [Federal District Civil Search](https://help.checkr.com/hc/en-us/ar
  name: Checkr Federal District Civil Search API
  phrasing_intents:
  - id: getFederalDistrictCivilSearch
    intent: Get a federal district civil search
    question: Has the federal district civil search I requested finished?
  phrasing_ops: 1
  slug: checkr-federal-district-civil-search-api
- baseURL: https://api.checkr.com/v1
  baseurl_source: declared
  description: Searches Federal District Criminal courts to verify felony and misdemeanor records identified by PACER. For more information, please see [Federal District Criminal Search](https://help.checkr.com/hc/e
  name: Checkr Federal District Criminal Search API
  phrasing_intents:
  - id: getFederalDistrictCriminalSearch
    intent: Get a federal district criminal search
    question: How do I see the results of a federal district criminal search?
  phrasing_ops: 1
  slug: checkr-federal-district-criminal-search-api
- baseURL: https://api.checkr.com/v1
  baseurl_source: declared
  description: The Forms I-9 resource provides all information about Forms I-9. It also allows to create a new Form I-9, retrieves details about ongoing I-9s (creating a CSV file) and also makes the PDF files for co
  name: Checkr Forms I-9 API
  phrasing_intents:
  - id: getFormI9
    intent: List Form I-9s
    question: Which I-9 forms have been created for my account?
  - id: createFormI9
    intent: Create a Form I-9
    question: How do I create a new I-9 form for a candidate?
  - id: getFormI9ID
    intent: Retrieve a Form I-9
    question: What are the details of one Form I-9?
  - id: getFormI9Pdf
    intent: Download a Form I-9 PDF
    question: How do I download the PDF of an I-9 form?
  phrasing_ops: 4
  slug: checkr-forms-i-9-api
- baseURL: https://api.checkr.com/v1
  baseurl_source: declared
  description: The Global Watchlist Search searches known domestic and international terrorist watchlists as well as the records of the Office of Inspector General (OIG), Excluded Parties List (EPL) and additional d
  name: Checkr Global Watchlist Search API
  phrasing_intents:
  - id: getGlobalWatchlistSearch
    intent: Get a global watchlist search
    question: How do I check the status of a global watchlist search?
  phrasing_ops: 1
  slug: checkr-global-watchlist-search-api
- baseURL: https://api.checkr.com/v1
  baseurl_source: declared
  description: 'Use the Hierarchy endpoint to structure your Account as a grouping of individual entities (Nodes) that represent your business with respect to your hiring and background check needs. The parent-child '
  name: Checkr Hierarchy (Enabled by request) API
  phrasing_intents:
  - id: updateAccountHierarchy
    intent: Create or replace the account hierarchy
    question: How do I upload a new account hierarchy?
  - id: getAccountHierarchy
    intent: Get the deprecated account hierarchy
    question: Is there still a deprecated endpoint that returns the full account hierarchy?
  - id: createAccountHierarchyNodes
    intent: Add nodes to an existing hierarchy
    question: Can I add new nodes to a hierarchy that already exists?
  - id: getAccountHierarchyStatus
    intent: Check the hierarchy ingestion status
    question: Has the latest hierarchy ingestion finished?
  phrasing_ops: 4
  slug: checkr-hierarchy-enabled-by-request-api
- baseURL: https://api.checkr.com/v1
  baseurl_source: declared
  description: 'In countries where third party access to criminal record information is restricted, Adverse Media Checks may be performed to access private databases, public sanctions lists, media sources, and other '
  name: Checkr International Adverse Media Search API
  phrasing_intents:
  - id: getInternationalAdverseMediaSearch
    intent: Get an international adverse media search
    question: Has the adverse media search for a candidate abroad finished?
  phrasing_ops: 1
  slug: checkr-international-adverse-media-search-api
- baseURL: https://api.checkr.com/v1
  baseurl_source: declared
  description: Criminal records check in supported countries. Criminal data is accessed from the appropriate database or agency. Refer to [International Screenings](https://help.checkr.com/hc/en-us/articles/36005610
  name: Checkr International Criminal Search API
  phrasing_intents:
  - id: getInternationalCriminalSearch
    intent: Get an international criminal search
    question: How do I check the results of an international criminal search?
  phrasing_ops: 1
  slug: checkr-international-criminal-search-api
- baseURL: https://api.checkr.com/v1
  baseurl_source: declared
  description: The verification of academic status of any educational level such as high school, college and post-grad may include institution name, dates of attendance, graduation/conferred date, degree obtained, m
  name: Checkr International Education Verification API
  phrasing_intents:
  - id: getInternationalEducationVerificaiton
    intent: Get an international education verification
    question: Has a candidate's foreign education been verified?
  phrasing_ops: 1
  slug: checkr-international-education-verification-api
- baseURL: https://api.checkr.com/v1
  baseurl_source: declared
  description: Verification of previous employment history may include employer’s name, dates of employment, position/title, reason for leaving, eligibility for rehire, and comments. Reasonable attempts will be made
  name: Checkr International Employment Verification API
  phrasing_intents:
  - id: getInternationalEmploymentVerification
    intent: Get an international employment verification
    question: Has the employer in a country outside the US confirmed the candidate's employment?
  phrasing_ops: 1
  slug: checkr-international-employment-verification-api
- baseURL: https://api.checkr.com/v1
  baseurl_source: declared
  description: 'A comprehensive search of multiple U.S. and International government watchlists which include the FBI’s Most Wanted list, Interpol''s Most Wanted lists, Office of Foreign Asset Control Sanction lists, '
  name: Checkr International Global Watchlist Search API
  phrasing_intents:
  - id: getInternationalGlobalWatchlistSearch
    intent: Get an international watchlist search
    question: Has an international global watchlist search finished?
  phrasing_ops: 1
  slug: checkr-international-global-watchlist-search-api
- baseURL: https://api.checkr.com/v1
  baseurl_source: declared
  description: Verifies that the candidate’s passport, national ID or driver’s license is authentic and validly in circulation. This check provides a multi-level validation process by inspecting document data and po
  name: Checkr International Identity Document Validation API
  phrasing_intents:
  - id: getInternationalIdentityDocumentValidation
    intent: Get an international identity document validation
    question: How do I check the result of an international identity document validation?
  phrasing_ops: 1
  slug: checkr-international-identity-document-validation-api
- baseURL: https://api.checkr.com/v1
  baseurl_source: declared
  description: Checks the validity of a driver license and where available, may include a detailed history of the candidate’s driving violations or license conditions. Canada only at this time. Refer to [Internation
  name: Checkr International Motor Vehicle Report API
  phrasing_intents:
  - id: getInternationalMotorVehicleReport
    intent: Get an international motor vehicle report
    question: What did an international motor vehicle check find for a driver in another country?
  phrasing_ops: 1
  slug: checkr-international-motor-vehicle-report-api
- baseURL: https://api.checkr.com/v1
  baseurl_source: declared
  description: 'Motor Vehicle Records originate from a state’s Department of Motor Vehicles, and include information related to a person’s driving history, including driver’s license status and restrictions, as well '
  name: Checkr Motor Vehicle Report API
  phrasing_intents:
  - id: getMotorVehicleReport
    intent: Get a motor vehicle report
    question: How do I get a motor vehicle report for a driver's license check?
  phrasing_ops: 1
  slug: checkr-motor-vehicle-report-api
- baseURL: https://api.checkr.com/v1
  baseurl_source: declared
  description: Checkr conducts a National Criminal Database Search as a routine part of all criminal background checks. The search queries 3,200 counties and over 900 million records across the United States, and pr
  name: Checkr National Criminal Search API
  phrasing_intents:
  - id: getNationalCriminalSearch
    intent: Get a national criminal search
    question: How do I see the results of a national criminal search?
  phrasing_ops: 1
  slug: checkr-national-criminal-search-api
- baseURL: https://api.checkr.com/v1
  baseurl_source: declared
  description: Nodes are the individual entities that comprise an Account Hierarchy. If hierarchy is enabled for your Checkr Account, this endpoint may be used to retrieve a list of all Account Nodes. To create Node
  name: Checkr Nodes API
  phrasing_intents:
  - id: nodesList
    intent: List nodes in the account hierarchy
    question: Which nodes make up my account hierarchy?
  - id: getNode
    intent: Get a node by custom ID
    question: How do I look up one node by its custom ID?
  - id: updateNode
    intent: Rename or retier a node
    question: How do I rename a node in the hierarchy?
  - id: deleteNode
    intent: Delete a node
    question: Can I delete a node that has continuous check subscriptions assigned?
  phrasing_ops: 4
  slug: checkr-nodes-api
- baseURL: https://api.checkr.com/v1
  baseurl_source: declared
  description: Use a Personal Reference Verification to verify a candidate’s personal credentials. For this screening, candidates are asked to supply a personal reference. Checkr then contacts the personal reference
  name: Checkr Personal Reference Verification API
  phrasing_intents:
  - id: getPersonalReferenceVerification
    intent: Get a personal reference verification
    question: Has the personal reference check on a candidate finished?
  phrasing_ops: 1
  slug: checkr-personal-reference-verification-api
- baseURL: https://api.checkr.com/v1
  baseurl_source: declared
  description: Use a Professional License Verification to verify a candidate's professional credentials.
  name: Checkr Professional License Verification API
  phrasing_intents:
  - id: getProfessionalLicenseVerification
    intent: Get a professional license verification
    question: Has a professional license verification been completed?
  phrasing_ops: 1
  slug: checkr-professional-license-verification-api
- baseURL: https://api.checkr.com/v1
  baseurl_source: declared
  description: The professional license resource represents a single certification or license issued to a candidate for qualification in a professional field. Candidates may have two existing professional license re
  name: Checkr Professional Licenses API
  phrasing_intents:
  - id: createProfessionalLicense
    intent: Add a professional license to a candidate
    question: How do I add a professional license to a candidate?
  - id: listOfProfessionalLicenses
    intent: List a candidate's professional licenses
    question: What professional licenses does a candidate hold?
  - id: deleteProfessionalLicenses
    intent: Delete a candidate's professional license
    question: How do I remove a professional license from a candidate?
  phrasing_ops: 3
  slug: checkr-professional-licenses-api
- baseURL: https://api.checkr.com/v1
  baseurl_source: declared
  description: Use a Professional Reference Verification to verify a candidate’s professional credentials. For this screening, candidates are asked to supply a professional reference. Checkr then contacts the profes
  name: Checkr Professional Reference Verification API
  phrasing_intents:
  - id: getProfessionalReferenceVerification
    intent: Get a professional reference verification
    question: How do I check the status of a professional reference verification?
  phrasing_ops: 1
  slug: checkr-professional-reference-verification-api
- baseURL: https://api.checkr.com/v1
  baseurl_source: declared
  description: Represents a division of an Account. Programs are typically used to identify clients, cost centers, or departments. A Program may have many Geos and may have many Packages.
  name: Checkr Programs API
  phrasing_intents:
  - id: programsList
    intent: List screening programs
    question: Which screening programs are set up in Checkr?
  - id: getProgram
    intent: Retrieve a screening program
    question: What are the settings of one screening program?
  phrasing_ops: 2
  slug: checkr-programs-api
- baseURL: https://api.checkr.com/v1
  baseurl_source: declared
  description: Represents candidate reported addresses on a Report.
  name: Checkr Report Addresses API
  phrasing_intents:
  - id: addressesListByReport
    intent: List addresses on a report
    question: What addresses are on a candidate's background check report?
  phrasing_ops: 1
  slug: checkr-report-addresses-api
- baseURL: https://api.checkr.com/v1
  baseurl_source: declared
  description: Report ETAs predict when screenings will complete for each background check report. This ETA provides a date for the estimated completion of a specific report, helping both you and your candidates pla
  name: Checkr Report ETA API
  phrasing_intents:
  - id: requestReportETA
    intent: Get when a report will be ready
    question: When will a background check report be ready?
  phrasing_ops: 1
  slug: checkr-report-eta-api
- baseURL: https://api.checkr.com/v1
  baseurl_source: declared
  description: Report Tags are defined by customers, and may be used to search Reports.
  name: Checkr Report Tags API
  phrasing_intents:
  - id: addTagToReport
    intent: Add a tag to a report
    question: How do I add a single tag to a report?
  - id: updateTagsForReport
    intent: Replace all tags on a report
    question: How do I overwrite every tag on a report?
  - id: getTagsForReport
    intent: List tags on a report
    question: What tags are attached to a background check report?
  - id: deleteTagFromReport
    intent: Remove a tag from a report
    question: How do I remove a tag from a report?
  phrasing_ops: 4
  slug: checkr-report-tags-api
- baseURL: https://api.checkr.com/v1
  baseurl_source: declared
  description: The School resource includes all relevant educational information for the specified Candidate. School resources are tied to the specified candidate, and do not transfer to other alumna within the syst
  name: Checkr Schools API
  phrasing_intents:
  - id: createSchoolForCandidate
    intent: Add a school to a candidate
    question: How do I add a university to a candidate's profile?
  - id: schoolsListByCandidate
    intent: List a candidate's schools
    question: What schools did a candidate attend?
  - id: schoolDelete
    intent: Remove an education school record
    question: Can I remove a degree or school from a candidate's background check?
  - id: getSchool
    intent: Get one education school record
    question: How do I see the degree and school details on a candidate's background check?
  phrasing_ops: 4
  slug: checkr-schools-api
- baseURL: https://api.checkr.com/v1
  baseurl_source: declared
  description: Represents an instant multi-state Sex Offender Registry Search. A nationwide search of all 50 states' and the District of Columbia’s sex offender registries for all levels of registered sex offenders.
  name: Checkr Sex Offender Registry Search API
  phrasing_intents:
  - id: getSexOffenderSearch
    intent: Get a sex offender registry search
    question: Has a sex offender registry search returned its results?
  phrasing_ops: 1
  slug: checkr-sex-offender-registry-search-api
- baseURL: https://api.checkr.com/v1
  baseurl_source: declared
  description: 'The SSN resource allows you to retrieve a candidate''s encrypted SSN. **Note**: Access to this endpoint requires an RSA key-pair for encryption. See [Configuring Encryption for Candidate SSN Endpoint]('
  name: Checkr SSN API
  phrasing_intents:
  - id: getCandidateSsn
    intent: Get a candidate's encrypted SSN
    question: How do I get a candidate's encrypted SSN?
  phrasing_ops: 1
  slug: checkr-ssn-api
- baseURL: https://api.checkr.com/v1
  baseurl_source: declared
  description: 'SSN Trace is typically the first screening run, and is used to verify that the input SSN exists, determine where and when it was issued, and to compile a list of all known aliases associated with the '
  name: Checkr SSN Trace API
  phrasing_intents:
  - id: getSsnTrace
    intent: Look up an SSN trace
    question: How do I see the result of an SSN trace?
  phrasing_ops: 1
  slug: checkr-ssn-trace-api
- baseURL: https://api.checkr.com/v1
  baseurl_source: declared
  description: 'The State Criminal Search returns criminal records from a selected state’s database, the content of which varies by state. Some states include records reported from all counties; some include records '
  name: Checkr State Criminal Search API
  phrasing_intents:
  - id: getStateCriminalSearch
    intent: Get a state criminal search
    question: Has the state criminal search I requested finished?
  phrasing_ops: 1
  slug: checkr-state-criminal-search-api
- baseURL: https://api.checkr.com/v1
  baseurl_source: declared
  description: The User resource includes user information and role assignments. Users can be invited and assigned roles from the Dashboard.
  name: Checkr Users API
  phrasing_intents:
  - id: usersList
    intent: List existing users
    question: Which users exist in my Checkr account?
  phrasing_ops: 1
  slug: checkr-users-api
- baseURL: https://api.checkr.com/v1
  baseurl_source: declared
  description: The User resource includes user information and role assignments. Users can be invited and assigned roles from the Dashboard.
  name: Checkr Worksites API
  phrasing_intents:
  - id: worksitesList
    intent: List I-9 worksites
    question: Which worksites have I set up for I-9 forms?
  - id: worksitesCreate
    intent: Create an I-9 worksite
    question: How do I add a worksite where an employee will fill out an I-9?
  - id: getWorksites
    intent: Get an I-9 worksite
    question: What address is on file for a particular worksite?
  - id: updateWorksites
    intent: Update an I-9 worksite
    question: Can I change the address of an existing worksite?
  - id: deleteWorksites
    intent: Delete an I-9 worksite
    question: Can I delete a worksite that still has I-9 forms attached?
  phrasing_ops: 5
  slug: checkr-worksites-api
artifact_total: 85
asyncapis:
- description: ''
  name: Checkr Webhooks
  slug: checkr-webhooks
collections:
- collection_type: open
  name: Checkr Account API
  slug: open-checkr-account-api
- collection_type: open
  name: Checkr Account Adverse Actions API
  slug: open-checkr-adverse-actions-api
- collection_type: open
  name: Checkr Account Candidates API
  slug: open-checkr-candidates-api
- collection_type: open
  name: Checkr Account Continuous Checks API
  slug: open-checkr-continuous-checks-api
- collection_type: open
  name: Checkr Account Documents API
  slug: open-checkr-documents-api
- collection_type: open
  name: Checkr Account Geos API
  slug: open-checkr-geos-api
- collection_type: open
  name: Checkr Account Invitations API
  slug: open-checkr-invitations-api
- collection_type: open
  name: Checkr Account Nodes and Hierarchy API
  slug: open-checkr-nodes-and-hierarchy-api
- collection_type: open
  name: Checkr Account Packages API
  slug: open-checkr-packages-api
- collection_type: open
  name: Checkr Account Reports API
  slug: open-checkr-reports-api
- collection_type: open
  name: Checkr Account Screenings API
  slug: open-checkr-screenings-api
- collection_type: open
  name: Checkr Account Subscriptions API
  slug: open-checkr-subscriptions-api
- collection_type: open
  name: Checkr Account Verifications API
  slug: open-checkr-verifications-api
- collection_type: open
  name: Checkr Account Webhooks API
  slug: open-checkr-webhooks-api
- collection_type: open
  name: Checkr API
  slug: open-checkr
common:
- group: design
  href: https://artifacts.apis.io/checkr/rules/checkr-rules.yml
  title: ''
  type: Spectral
  url: rules/checkr-rules.yml
- group: design
  href: https://artifacts.apis.io/checkr/json-ld/checkr-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/checkr-context.jsonld
- group: design
  href: https://artifacts.apis.io/checkr/vocabulary/checkr-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/checkr-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/checkr/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/checkr/asyncapi/checkr-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/checkr-webhooks.yml
- group: design
  href: https://artifacts.apis.io/checkr/data-model/checkr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/checkr-data-model.yml
- group: operate
  href: https://artifacts.apis.io/checkr/changelog/checkr-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/checkr-changelog.yml
- group: design
  href: https://artifacts.apis.io/checkr/conventions/checkr-conventions.yml
  title: ''
  type: Conventions
  url: conventions/checkr-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.checkr.com/
- group: design
  href: https://artifacts.apis.io/checkr/errors/checkr-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/checkr-problem-types.yml
- group: design
  href: https://artifacts.apis.io/checkr/conformance/checkr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/checkr-conformance.yml
- group: other
  href: https://artifacts.apis.io/checkr/overlays/checkr-account-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/checkr-account-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/checkr/llms/checkr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/checkr-llms.txt
- group: other
  href: https://artifacts.apis.io/checkr/a2a/checkr-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/checkr-a2a.yml
- group: agent
  href: https://artifacts.apis.io/checkr/mcp/checkr-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/checkr-mcp.yml
- group: agent
  href: https://artifacts.apis.io/checkr/well-known/checkr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/checkr-well-known.yml
- group: other
  href: https://artifacts.apis.io/checkr/hosts/checkr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/checkr-hosts.yml
- group: build
  href: https://artifacts.apis.io/checkr/integrations/checkr-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/checkr-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/checkr/vendors/checkr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/checkr-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://checkr.com/legal/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://help.checkr.com/s/
- group: operate
  title: ''
  type: StatusPage
  url: https://truework.statuspage.io/
- group: start
  title: ''
  type: SignUp
  url: https://checkr.com/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://checkr.com/legal/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://checkr.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://checkr.com/company/press
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.checkr.com/embeds/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://docs.checkr.com/apis/openapi.md
- group: company
  title: ''
  type: Blog
  url: https://checkr.com/blog
- group: other
  href: https://artifacts.apis.io/checkr/capabilities/checkr-capability-edges.yml
  title: Checkr Business Capability Map
  type: CapabilityMap
  url: capabilities/checkr-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/checkr/agentic-access/checkr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/checkr-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/checkr/security/checkr-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/checkr-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/checkr/security/checkr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/checkr-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/checkr/authentication/checkr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/checkr-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/checkr
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/checkr
- group: company
  title: ''
  type: Website
  url: https://checkr.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.checkr.com/
- group: commercial
  href: https://artifacts.apis.io/checkr/plans/checkr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/checkr-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/checkr/rate-limits/checkr-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/checkr-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/checkr/finops/checkr-finops.yml
  title: ''
  type: FinOps
  url: finops/checkr-finops.yml
- group: other
  href: https://artifacts.apis.io/checkr/compliance/checkr-compliance.yml
  title: ''
  type: Attestations
  url: compliance/checkr-compliance.yml
created: '2026-07-03'
description: Checkr is a technology-driven background check platform for employment screening. Its REST API lets employers, staffing firms, and platform partners run compliant background checks programmatically - creating candidates, sending invitations, ordering packages, and retrieving reports composed of individual screenings (SSN trace, county/state/national/federal criminal searches, sex offender registry, motor vehicle records, education and employment verifications, and more). The API also covers adverse action workflows, continuous checks and subscriptions, node/hierarchy and geo account structure, Form I-9, documents, and webhooks for event-driven report status updates. Authentication is HTTP Basic auth with a secret API key, with OAuth for Checkr Partner integrations.
finops:
- has_sources: true
  method: generated
  name: Checkr Finops
  primary_unit: ''
  service_category: Background Screening and Compliance
  slug: checkr-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/checkr.png
jsonld:
- class_count: 91
  name: Checkr Context
  property_count: 245
  slug: checkr-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.checkr.com over HTTP.
  name: Checkr MCP Server
  slug: checkr
modified: '2026-10-06'
name: Checkr
nav: Providers
network: true
overview: 'Checkr publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 56 APIs, including Account API, Adverse Actions API, Candidates API, and 53 more. Tagged areas include Background Checks, Employment Screening, Compliance, Human Resources, and Identity Verification.


  The Checkr catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Checkr''s developer surface includes changelog, support, signup flow, pricing, getting-started guide, API reference, engineering blog, and 35 more developer resources.'
plans:
- name: Checkr Plans Pricing
  plan_count: 5
  slug: checkr-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 2
  name: Checkr Rate Limits
  slug: checkr-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Checkr API Rules
  rule_count: 68
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 12
  slug: checkr-rules
score:
  band: strong
  composite: 57.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 18.8
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.52
  coverage:
    artifact_dirs: 36
    catalog_earned: 58.8
    catalog_earned_first_party: 0.0
    catalog_gap: 56.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 22.0
    contract_quality: 77.6
    developer_ergonomics: 49.4
    discoverability: 76.7
    operational_transparency: 45.2
  previous_composite: 57.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 56
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/checkr/checkr-2026-07-25T205136.png
security:
- kind: authentication
  name: Checkr Authentication
  slug: checkr-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Checkr Domain Security
  slug: checkr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Checkr Trust Center
  slug: checkr-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 3
skills:
- name: checkr-employer-management
  slug: checkr-employer-management
  url: https://artifacts.apis.io/checkr/skills/checkr-employer-management.md
- name: checkr-manage-webhooks
  slug: checkr-manage-webhooks
  url: https://artifacts.apis.io/checkr/skills/checkr-manage-webhooks.md
- name: checkr-reports-workflow
  slug: checkr-reports-workflow
  url: https://artifacts.apis.io/checkr/skills/checkr-reports-workflow.md
slug: checkr
tags:
- Background Checks
- Employment Screening
- Compliance
- Human Resources
- Identity Verification
- Criminal Records
- Recruiting
website: https://checkr.com
---
