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
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 170
  human_in_the_loop: 3
  name: ADP Agentic Access
  operation_count: 373
  slug: adp-agentic-access
  summary_line: 373 operations · 170 acting · 3 human-in-the-loop
api_count: 61
apis:
- description: The ADP Embedded Payroll API enables ISVs and platforms to embed ADP payroll capabilities directly into their applications. REST APIs support payroll processing, tax compliance, and workforce manageme
  name: ADP Embedded Payroll API
  slug: adp-embedded-payroll-api
- description: The ADP Benefits Administration API provides access to employee benefits enrollment, eligibility, and plan data. APIs support benefits carrier connectivity, open enrollment workflows, and benefits dat
  name: ADP Benefits Administration API
  slug: adp-benefits-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Organizational unit management
  name: ADP Organizations API
  phrasing_intents:
  - id: listDepartments
    intent: List organizational departments
    question: What departments exist in our company structure?
  phrasing_ops: 1
  slug: adp-organizations-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Payroll instructions and overrides
  name: ADP PayrollInstructions API
  phrasing_intents:
  - id: listPayrollInstructions
    intent: List pending payroll instructions
    question: Which bonuses, deductions or garnishments are set up for the next payroll run?
  - id: createPayrollInstruction
    intent: Add a bonus, deduction or garnishment to payroll
    question: How do I add a one-time bonus to an associate's next paycheck?
  phrasing_ops: 2
  slug: adp-payrollinstructions-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker (employee) data access
  name: ADP Workers API
  phrasing_intents:
  - id: listWorkers
    intent: List employees and contractors
    question: Who are the active employees and contractors in my organization?
  - id: getWorker
    intent: Get a worker's record
    question: What personal and job details are stored for one worker?
  - id: getWorkerWorkAssignments
    intent: List a worker's positions
    question: Which positions has a worker held over time?
  - id: hireWorker
    intent: Hire a new employee or contractor
    question: How do I onboard a new employee into ADP HCM?
  - id: terminateWorker
    intent: End a worker's employment
    question: How do I end an employee's employment through ADP?
  phrasing_ops: 5
  slug: adp-workers-api
- description: ADP's change-data-capture surface. When data changes in an ADP product ADP generates an event notification and delivers it either into the subscriber's FIFO message queue, drained with GET/DELETE /cor
  name: ADP Event Notifications API
  slug: event-notifications-api
- description: ADP Embedded Payroll lets a software platform embed complete RUN Powered by ADP payroll screens — "Journeys" for People, Payroll, Reports, Taxes, Onboarding and Settings — inside its own product via a
  name: ADP Embedded Payroll (RUN)
  slug: embedded-payroll
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: A worker additional remuneration add management
  name: ADP Add Additional Remuneration API
  phrasing_intents:
  - id: 78708634-037d-4c4b-bcad-238256416f88
    intent: Get metadata for adding additional remuneration
    question: What does the additional remuneration add event need before I can send it?
  - id: 6ccb9f21-b1c3-459a-b4f0-227901812f93
    intent: Add additional remuneration to a worker
    question: How do I add a bonus or commission to a worker's pay?
  phrasing_ops: 2
  slug: adp-add-additional-remuneration-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker personal contact add management events.
  name: ADP Add Personal Contact API
  phrasing_intents:
  - id: 53a14843-8b28-462a-a57c-eb67dba354f7
    intent: Get personal contact add event metadata
    question: What does the personal contact add event look like before I send it?
  - id: 9c31c52d-47bc-44d9-8b35-7915e8ec38ea
    intent: Add a personal contact
    question: How do I add an emergency contact for an associate?
  phrasing_ops: 2
  slug: adp-add-personal-contact-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Work schedule add day management events
  name: ADP Add Schedule Day API
  phrasing_intents:
  - id: db27d2fb-0e5f-4204-afb5-62437747a853
    intent: Get work schedule day add metadata
    question: What does the work schedule day add event expect?
  - id: c351925f-501d-494a-ad97-a3ddc980f314
    intent: Add a day to an employee's schedule
    question: How does a manager add a new day to an employee's schedule?
  phrasing_ops: 2
  slug: adp-add-schedule-day-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Add a new work assignment
  name: ADP Add Work Assignment API
  phrasing_intents:
  - id: 58e328f3-49c9-4527-a280-3a244db6f858
    intent: Add a work assignment for a worker
    question: How do I add a new position for an employee in Workforce Now?
  - id: 47d98b18-3dc7-4d06-923d-f08ca1f67518
    intent: Get the work assignment meta for a worker
    question: What work assignment fields and values does Workforce Now accept for a worker?
  phrasing_ops: 2
  slug: adp-add-work-assignment-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Work schedule add management events
  name: ADP Add Work Schedule API
  phrasing_intents:
  - id: f9ede8ae-2541-4c2a-a80a-f6419a001f43
    intent: Add a work schedule for an employee
    question: How do I add a weekly work schedule for an employee?
  - id: 66a34e47-e6ce-4068-8b01-2ebde3bbcf56
    intent: Get work schedule add metadata
    question: What metadata do I need to add a work schedule?
  phrasing_ops: 2
  slug: adp-add-work-schedule-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker business communication email add management events.
  name: ADP Add Worker Business Email API
  phrasing_intents:
  - id: 3083c9f3-7814-406b-84c8-75ba79d40da8
    intent: Add a business email to a worker
    question: How do I add a business email address for an employee?
  phrasing_ops: 1
  slug: adp-add-worker-business-email-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker business communication fax add management events.
  name: ADP Add Worker Business Fax API
  phrasing_intents:
  - id: 0e61f5d5-b99e-45b1-bdb8-44b613c56fe6
    intent: Add a business fax number to a worker
    question: How do I add a business fax number to an employee's record?
  phrasing_ops: 1
  slug: adp-add-worker-business-fax-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker business communication landline add management events.
  name: ADP Add Worker Business Landline API
  phrasing_intents:
  - id: 4650cc32-c19e-4ec1-826b-1498059fdb2f
    intent: Add a business landline to a worker
    question: How do I add a business landline to a worker's profile in ADP Workforce Now?
  phrasing_ops: 1
  slug: adp-add-worker-business-landline-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker business communication mobile add management events.
  name: ADP Add Worker Business Mobile API
  phrasing_intents:
  - id: 7b11fc33-d8a3-4549-8ed8-d5cd52125740
    intent: Add a worker's business mobile number
    question: How does an associate add their business mobile number?
  phrasing_ops: 1
  slug: adp-add-worker-business-mobile-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker business communication pager add management events.
  name: ADP Add Worker Business Pager API
  phrasing_intents:
  - id: 46cfccc0-efb9-4846-9075-3d19ac74c922
    intent: Add a business pager number to a worker
    question: How do I add a pager number for an associate's business communication?
  phrasing_ops: 1
  slug: adp-add-worker-business-pager-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker government id add management events
  name: ADP Add Worker Government ID API
  phrasing_intents:
  - id: 7d8058ee-b9a8-4740-a794-2b01ea95c2f1
    intent: Add a government ID to a worker
    question: How do I add a Social Security number to a worker's record?
  phrasing_ops: 1
  slug: adp-add-worker-government-id-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker legal address add management events
  name: ADP Add Worker Legal Address API
  phrasing_intents:
  - id: 8107f08b-ecba-4eeb-9d4a-eceb79539daf
    intent: Add a worker's legal address
    question: How does a worker add their legal address to Workforce Now?
  phrasing_ops: 1
  slug: adp-add-worker-legal-address-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker personal address add management events
  name: ADP Add Worker Personal Address API
  phrasing_intents:
  - id: 3d94e7ed-1f41-4ad9-b00a-4bb27af419f8
    intent: Add a worker's personal address
    question: How does a worker add a personal address to their profile?
  phrasing_ops: 1
  slug: adp-add-worker-personal-address-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker personal communication email add management events.
  name: ADP Add Worker Personal Email API
  phrasing_intents:
  - id: 6bd32219-6a80-47af-a923-f1ff57f33922
    intent: Add a personal email to a worker
    question: How does a worker add their own personal email address?
  phrasing_ops: 1
  slug: adp-add-worker-personal-email-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker personal communication fax add management events.
  name: ADP Add Worker Personal Fax API
  phrasing_intents:
  - id: 55f1c849-c08d-4d55-881d-7a157a4394a5
    intent: Add a personal fax number to a worker
    question: How does a worker add their personal fax number?
  phrasing_ops: 1
  slug: adp-add-worker-personal-fax-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker personal communication landline add management events.
  name: ADP Add Worker Personal Landline API
  phrasing_intents:
  - id: 240d9c23-f348-418b-be37-7843c4083cb9
    intent: Add a worker's personal landline
    question: How does a worker add their personal landline number?
  phrasing_ops: 1
  slug: adp-add-worker-personal-landline-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker personal communication mobile add management events.
  name: ADP Add Worker Personal Mobile API
  phrasing_intents:
  - id: fd8c9edc-fd92-40b0-b313-8581b963ddaa
    intent: Add a worker's personal mobile number
    question: How does a worker add their own personal mobile number?
  phrasing_ops: 1
  slug: adp-add-worker-personal-mobile-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker personal communication pager add management events.
  name: ADP Add Worker Personal Pager API
  phrasing_intents:
  - id: 98242882-9b2d-4fdb-ad5f-89490d782a02
    intent: Add a personal pager number to a worker
    question: How do I add a personal pager number for an employee?
  phrasing_ops: 1
  slug: adp-add-worker-personal-pager-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: API to manage the applicant's assessment by the external agency
  name: ADP Applicant's External Assessment API
  phrasing_intents:
  - id: 374402a1-a1d4-4f38-9dae-19df7c578f85
    intent: Report an applicant's background assessment status
    question: How does an external agency report a background check result for a job applicant?
  phrasing_ops: 1
  slug: adp-applicant-s-external-assessment-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: API to manage the applicant's background screening by the external agency
  name: ADP Applicant's External Screening API
  phrasing_intents:
  - id: d020f50f-0818-4ef3-9bb5-1d926852cd85
    intent: Start an external screening package
    question: How do I create a background screening package for external agencies?
  - id: 7126949c-4061-4b8f-a7aa-2a767865af8d
    intent: Change an external screening status
    question: How do I change the external screening status of a package?
  - id: b6e88159-4bfc-459d-9a79-489f14f09a37
    intent: Start an external background screening
    question: How do I start an external background screening for an applicant?
  phrasing_ops: 3
  slug: adp-applicant-s-external-screening-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: APIs to manage associate preferred gender pronoun
  name: ADP Associate Preferred Gender Pronoun API
  phrasing_intents:
  - id: 083b81de-2019-41ad-bb9f-19205be58ba8
    intent: Change an associate's preferred gender pronoun
    question: How do I change an associate's preferred gender pronoun in ADP?
  - id: 34250fe6-f217-4112-a3dc-bfdeb12ed632
    intent: Get pronoun change event metadata
    question: What metadata does the pronoun change event return?
  phrasing_ops: 2
  slug: adp-associate-preferred-gender-pronoun-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Validation Table - Associate Work Locations
  name: ADP Associate Work Locations API
  phrasing_intents:
  - id: 8892c480-b9ae-47e4-ba82-6b1d7c5c2387
    intent: Add an associate work location code
    question: How do I add a new work location code for associates?
  - id: b0192620-cc68-4882-a07f-92a4a1fd4bd4
    intent: List associate work location codes
    question: Which work locations are set up for associates in my validation tables?
  phrasing_ops: 2
  slug: adp-associate-work-locations-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: List all beneficiaries
  name: ADP Beneficiaries API
  phrasing_intents:
  - id: 02add557-2d7d-4c2c-921c-3e5ec87f9135
    intent: List an associate's beneficiaries
    question: Which beneficiaries are on file for an associate?
  phrasing_ops: 1
  slug: adp-beneficiaries-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Validation Table - Business Units
  name: ADP Business Units API
  phrasing_intents:
  - id: df5e396a-5bed-4ea5-a268-82c9cb34cc44
    intent: Add a business unit code
    question: How do I add a new business unit code to the validation table?
  - id: 630627bc-5fb0-4fc0-bae8-392eb27e3272
    intent: List business unit codes
    question: What business unit codes are set up in my validation table?
  phrasing_ops: 2
  slug: adp-business-units-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker cancel worker leave management events.
  name: ADP Cancel Worker Leave API
  phrasing_intents:
  - id: ec9a4aa4-55e1-4a74-a049-90df41e872de
    intent: Get the cancel leave event metadata
    question: What does the worker leave cancellation event look like before I submit it?
  - id: 5723b54d-cd30-4fc9-a2f4-f761bb76803b
    intent: Cancel a worker's leave request
    question: How do I cancel a worker's leave request?
  phrasing_ops: 2
  slug: adp-cancel-worker-leave-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Organization certification add management events.
  name: ADP Certification Add API
  phrasing_intents:
  - id: bcccbf34-4cfa-42d8-8ef9-109a406f64c3
    intent: Get the add-certification event metadata
    question: What does the add-certification event expect for its metadata?
  - id: 91bb561c-1808-499a-b5cf-0580f0a0f0ff
    intent: Add an associate's certification
    question: How do I add a certification to an associate's profile?
  phrasing_ops: 2
  slug: adp-certification-add-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Organization certification change management events.
  name: ADP Certification Change API
  phrasing_intents:
  - id: 59ce4894-e250-40eb-8c08-78ff71551d33
    intent: Record a change to an associate's certification
    question: How do I report that an associate's certification has changed?
  - id: a95c854f-df38-439f-98ef-4a219772204a
    intent: Get metadata for a certification change event
    question: What metadata does a certification change event carry?
  phrasing_ops: 2
  slug: adp-certification-change-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Organization certification remove management events.
  name: ADP Certification Remove API
  phrasing_intents:
  - id: 7b4667af-06ce-4f8f-a103-591c82d79308
    intent: Remove an associate's certification
    question: How do I remove a certification from an associate's profile?
  - id: 6c435a85-8324-4423-871e-2218f9c92121
    intent: Get certification removal event metadata
    question: What does the certification removal event schema look like?
  phrasing_ops: 2
  slug: adp-certification-remove-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: List all certifications
  name: ADP Certifications API
  phrasing_intents:
  - id: a201c6dc-a34d-4969-9127-a359cd96b949
    intent: Get the certification meta for an associate
    question: What certification types and fields does the talent certifications API support for an associate?
  - id: 7d18a93a-6c6c-4559-82b0-885ec9e0b45e
    intent: Get one certification for an associate
    question: How do I look up a single certification held by an associate?
  - id: 866d0ca8-7996-4f11-9089-57935027b488
    intent: List an associate's certifications
    question: Which certifications has an associate earned?
  phrasing_ops: 3
  slug: adp-certifications-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: A worker additional remuneration change management
  name: ADP Change Additional Remuneration API
  phrasing_intents:
  - id: e66830d3-e355-4d96-b0b0-cef07c56ad62
    intent: Get the change additional remuneration event metadata
    question: What does the change additional remuneration event metadata contain?
  - id: 74244f92-34ac-4487-9590-87c7358b1f9f
    intent: Remove a bonus or commission from a worker
    question: How do I remove a bonus or commission from an employee's record?
  phrasing_ops: 2
  slug: adp-change-additional-remuneration-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: A worker base remuneration change management
  name: ADP Change Base Remuneration API
  phrasing_intents:
  - id: 7ebe5982-c41c-4f66-a5c8-0ffa90c0b521
    intent: Get base remuneration change metadata
    question: What metadata do I need to change a worker's base remuneration?
  - id: c73b83c7-2750-4683-9ee0-718c55c7c96a
    intent: Change a worker's base remuneration
    question: How do I change a worker's base remuneration?
  phrasing_ops: 2
  slug: adp-change-base-remuneration-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker's birth date change management events.
  name: ADP Change Birth Date API
  phrasing_intents:
  - id: 97e6f132-cfef-4db4-ab0d-93ec55a6c01e
    intent: Record a worker's changed birth date
    question: How do I update a worker's birth date in Workforce Now?
  phrasing_ops: 1
  slug: adp-change-birth-date-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker birth name change management events.
  name: ADP Change Birth Name API
  phrasing_intents:
  - id: 02b50028-cf8a-4b1e-ab98-cd905c6b2ea5
    intent: Change a worker's birth name
    question: How do I update a worker's birth name in ADP Workforce Now?
  - id: 81b714ee-ab42-42be-b053-63adaa662f40
    intent: Get birth name change event metadata
    question: What metadata does a worker birth name change event carry?
  phrasing_ops: 2
  slug: adp-change-birth-name-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker's gender change management events.
  name: ADP Change Gender API
  phrasing_intents:
  - id: 91a2666e-f8d3-41f3-aa18-72386b799490
    intent: Change a worker's gender
    question: How do I change a worker's gender in Workforce Now?
  phrasing_ops: 1
  slug: adp-change-gender-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker legal name change management events.
  name: ADP Change Legal Name API
  phrasing_intents:
  - id: 9964e2da-cb90-4588-b51b-3aac8598e3ae
    intent: Get the legal name change event metadata
    question: What does the legal name change event metadata contain?
  - id: d699f9fa-1229-4821-a86a-0932e9146fe9
    intent: Submit a worker's legal name change
    question: How does a worker change their legal name?
  phrasing_ops: 2
  slug: adp-change-legal-name-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Pay distribution change management events
  name: ADP Change Pay Distribution API
  phrasing_intents:
  - id: 64b8cddd-86b7-4851-bd6a-8caf12e24ca0
    intent: Get pay distribution change event metadata
    question: What event metadata does the pay distribution change endpoint publish?
  - id: fb5b93af-6949-4acc-8ee0-c817ac90fbb0
    intent: Replace an employee's direct deposit pay distribution
    question: How do I change how an employee's pay is split between accounts?
  phrasing_ops: 2
  slug: adp-change-pay-distribution-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker person amount custom field management
  name: ADP Change Person Custom Amount API
  phrasing_intents:
  - id: 94413adc-2f9b-4ae9-8b7c-96727f761eee
    intent: Change a person custom amount field
    question: How do I change a custom amount field on a worker's record?
  - id: 394b81f8-fe8e-4a26-b919-2ba36a2c08fd
    intent: Get metadata for a person custom amount change
    question: What does the metadata for a person custom amount change event look like?
  phrasing_ops: 2
  slug: adp-change-person-custom-amount-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker person code custom field management
  name: ADP Change Person Custom Code API
  phrasing_intents:
  - id: fb075784-166c-4e38-ba8a-5045c33a2ae7
    intent: Change a worker's person custom code
    question: How do I change a worker's person custom field that is a code?
  - id: 43af4d64-ff6f-4ef1-87e4-a935f98e3ad6
    intent: Get metadata for a person custom code change
    question: What metadata does a person custom code change event carry?
  phrasing_ops: 2
  slug: adp-change-person-custom-code-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker person date custom field management
  name: ADP Change Person Custom Date API
  phrasing_intents:
  - id: 08af42b4-a29c-4aa0-b60b-a1d3af7942fc
    intent: Get metadata for a person custom date change
    question: What does the metadata event look like for a worker changing a custom date field?
  - id: a06c741f-21ba-43b7-ba0b-c2dc5d4c7a47
    intent: Change a worker's custom date field
    question: How does a worker change a custom date field on their profile?
  phrasing_ops: 2
  slug: adp-change-person-custom-date-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker person indicator custom field management
  name: ADP Change Person Custom Indicator API
  phrasing_intents:
  - id: 8bde6bf8-9ee9-40a0-bd99-9a55c8302551
    intent: Submit a person custom indicator change
    question: How do I record that a worker changed a custom indicator field on their person record in ADP Workforce Now?
  - id: 5c30ca4d-4948-4818-b9c6-74e2e4458030
    intent: Get metadata for a person custom indicator change
    question: What metadata does a person custom indicator change event carry?
  phrasing_ops: 2
  slug: adp-change-person-custom-indicator-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker person number custom field management
  name: ADP Change Person Custom Number API
  phrasing_intents:
  - id: aded07ac-8c42-459d-a103-192442b984c4
    intent: Change a worker's person custom number field
    question: How do I change a number-type custom field on a worker's person record in ADP Workforce Now?
  - id: f90859ef-10be-43a1-88ed-4103d361dc23
    intent: Get metadata for changing a person custom number
    question: What does the change-person-custom-number event expect?
  phrasing_ops: 2
  slug: adp-change-person-custom-number-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker person percentage custom field management
  name: ADP Change Person Custom Percentage API
  phrasing_intents:
  - id: 3450f055-4e62-4f9c-8e6a-64c5276174fd
    intent: Submit a worker's custom percentage change
    question: How do I submit a change to a person custom field that holds a percentage in ADP Workforce Now?
  - id: b4619783-f911-4886-ada3-0aba10658d9f
    intent: Get metadata for a custom percentage change event
    question: What metadata does a custom percentage change event carry?
  phrasing_ops: 2
  slug: adp-change-person-custom-percentage-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker person string custom field management
  name: ADP Change Person Custom String API
  phrasing_intents:
  - id: 30987344-293f-4b9b-bbdb-d509d1ce0f00
    intent: Change a person custom string
    question: Can I update a custom string field on a worker's record?
  - id: c74107ef-b627-4ea7-8749-4a9b7a308c37
    intent: Get metadata for a custom string change event
    question: What does the custom string change event metadata look like?
  phrasing_ops: 2
  slug: adp-change-person-custom-string-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker person telephone custom field management
  name: ADP Change Person Custom Telephone API
  phrasing_intents:
  - id: 23f7a3fa-6d69-4947-99ae-506cfb9dc43c
    intent: Get the telephone change event metadata
    question: What does the telephone change event metadata look like?
  - id: 19c3b53e-4a1a-4a23-ac16-7bbae330381b
    intent: Record a worker's phone number change
    question: How do I record a worker's new phone number?
  phrasing_ops: 2
  slug: adp-change-person-custom-telephone-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker personal contact change management events.
  name: ADP Change Personal Contact API
  phrasing_intents:
  - id: 5b01c36b-f732-4e7b-8de6-a6310dc4d257
    intent: Update a worker's personal contact
    question: How does a worker change an emergency contact on file?
  - id: f85d8a32-1b40-4500-ac09-46795394c1de
    intent: Get personal contact change event metadata
    question: What metadata does a personal contact change event carry?
  phrasing_ops: 2
  slug: adp-change-personal-contact-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker preferred name change management events.
  name: ADP Change Preferred Name API
  phrasing_intents:
  - id: 53a70918-aa52-474f-903a-63380054558a
    intent: Get preferred name change metadata
    question: What does a preferred name change event look like before I submit it?
  - id: b5fdc698-b876-4265-b167-0784a4f5e145
    intent: Change a worker's preferred name
    question: How does a worker change their preferred name in Workforce Now?
  phrasing_ops: 2
  slug: adp-change-preferred-name-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker's race change management events.
  name: ADP Change Race API
  phrasing_intents:
  - id: ee7c2c89-ce24-41fe-b7bd-fb48a936f35c
    intent: Record a worker's change in race classification
    question: How does a worker update how their race is classified in Workforce Now?
  phrasing_ops: 1
  slug: adp-change-race-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Work schedule change day management events
  name: ADP Change Schedule Day API
  phrasing_intents:
  - id: a031154e-07fb-4851-abda-e86fba47eafe
    intent: Change a day on an employee's schedule
    question: How does a manager change one specific day on an employee's work schedule?
  - id: 128e9cc5-ee49-44cb-b9bd-ea51d2ccb361
    intent: Get metadata for a schedule change event
    question: What metadata does a work schedule change event carry?
  phrasing_ops: 2
  slug: adp-change-schedule-day-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Work schedule change entry management events
  name: ADP Change Schedule Entry API
  phrasing_intents:
  - id: 298473ea-02f5-477f-a3d6-39fdb1ac734a
    intent: Change an employee's work schedule entry
    question: How does a manager change an employee's shift on the work schedule?
  phrasing_ops: 1
  slug: adp-change-schedule-entry-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: A worker standard hours change management
  name: ADP Change Standard Hours API
  phrasing_intents:
  - id: dc44f119-eb8d-4672-bc4d-19b5360e6d74
    intent: Change a worker's standard hours
    question: How do I change the number of standard hours for a worker's work assignment in ADP Workforce Now?
  phrasing_ops: 1
  slug: adp-change-standard-hours-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Work schedule change management events
  name: ADP Change Work Schedule API
  phrasing_intents:
  - id: d9252c01-5f83-4bd6-9067-5b664129fe6f
    intent: Change an employee's work schedule
    question: How does a manager change an employee's existing work schedule?
  - id: ba7ae95f-24bc-4278-ae5e-d6dde8bd0fb3
    intent: Get work schedule change event metadata
    question: What metadata is needed to submit a work schedule change event?
  phrasing_ops: 2
  slug: adp-change-work-schedule-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker business communication email change management events.
  name: ADP Change Worker Business Email API
  phrasing_intents:
  - id: d5ab7379-153c-4223-acae-13d5dc71726c
    intent: Change a worker's business email
    question: How do I change an employee's business email address?
  phrasing_ops: 1
  slug: adp-change-worker-business-email-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker business communication fax change management events.
  name: ADP Change Worker Business Fax API
  phrasing_intents:
  - id: d8e318de-7771-4fd3-91b7-e217d3fcbdcb
    intent: Change a worker's business fax number
    question: How do I change a worker's business fax number in ADP Workforce Now?
  phrasing_ops: 1
  slug: adp-change-worker-business-fax-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker business communication landline change management events.
  name: ADP Change Worker Business Landline API
  phrasing_intents:
  - id: f87c7664-649e-48d4-8986-63449cb7d13f
    intent: Change a worker's business landline
    question: How does an employee report a change to their business landline in ADP Workforce Now?
  phrasing_ops: 1
  slug: adp-change-worker-business-landline-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker business communication mobile change management events.
  name: ADP Change Worker Business Mobile API
  phrasing_intents:
  - id: d9362b8d-6cf2-45a5-8955-a1f516c16f4c
    intent: Change a worker's business mobile number
    question: How does a worker update their business mobile number?
  phrasing_ops: 1
  slug: adp-change-worker-business-mobile-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker business communication pager change management events.
  name: ADP Change Worker Business Pager API
  phrasing_intents:
  - id: 64574ffb-c846-48fe-b7cc-3d1d75ff8988
    intent: Change a worker's business pager number
    question: How do I change an associate's business pager number?
  phrasing_ops: 1
  slug: adp-change-worker-business-pager-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker percentage custom field management
  name: ADP Change Worker Custom Percentage API
  phrasing_intents:
  - id: 9ff4e185-0f86-4e67-bbf8-28a85d2f9e1d
    intent: Get metadata for a custom percentage change event
    question: What does the metadata for a worker custom percentage change event look like?
  - id: 247cdbe6-3c0e-4418-aac7-b34dbcd4092b
    intent: Record a worker's custom percentage change
    question: How does a worker record a change to a custom percentage field?
  phrasing_ops: 2
  slug: adp-change-worker-custom-percentage-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker telephone custom field management
  name: ADP Change Worker Custom Telephone API
  phrasing_intents:
  - id: 78ba26d3-c581-47ea-bb22-90066c9d543b
    intent: Submit a worker's custom telephone field change
    question: How do I submit a change to a worker's custom telephone field in ADP Workforce Now?
  - id: d2da4103-9fc7-4224-81d1-e60a619cb1c3
    intent: Get metadata for a worker custom telephone change
    question: What does the change event for a worker's custom telephone field look like?
  phrasing_ops: 2
  slug: adp-change-worker-custom-telephone-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker change worker gender identity management events.
  name: ADP Change Worker Gender Identity API
  phrasing_intents:
  - id: 4b295331-eba6-4514-a496-9aef2ca2617f
    intent: Change a worker's gender self-ID
    question: How do I change a worker's gender identity self-ID?
  - id: e355b6a3-acbf-4126-a3be-3265be8be1d4
    intent: Get gender identity change event metadata
    question: What metadata does a gender identity change event carry?
  phrasing_ops: 2
  slug: adp-change-worker-gender-identity-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker government id change management events
  name: ADP Change Worker Government ID API
  phrasing_intents:
  - id: 1674eff8-a08c-4b9f-861d-8321587b0c2e
    intent: Record a change to a worker's government ID
    question: How do I log a new government ID for an employee?
  phrasing_ops: 1
  slug: adp-change-worker-government-id-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker person highest level educational change management events.
  name: ADP Change Worker Highest Education Level API
  phrasing_intents:
  - id: 2fd919a0-2707-4477-83b3-0bee2482ae65
    intent: Record a change to a worker's highest education level
    question: How do I update the highest education level recorded for an associate?
  - id: 9b540c73-f3f6-4196-98f1-8fdd7cfd46aa
    intent: Get metadata for an education level change event
    question: What metadata does an education level change event carry?
  phrasing_ops: 2
  slug: adp-change-worker-highest-education-level-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker change worker leave management events.
  name: ADP Change Worker Leave API
  phrasing_intents:
  - id: 4790b3b0-1937-4ded-b1cb-10fbe6fb4171
    intent: Change a worker's leave request
    question: How do I change an employee's leave request?
  - id: 13022cef-ee8f-4fa9-af5c-510b428a7dd8
    intent: Get metadata for a leave change event
    question: What metadata does a worker leave change event carry?
  phrasing_ops: 2
  slug: adp-change-worker-leave-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker legal address change management events
  name: ADP Change Worker Legal Address API
  phrasing_intents:
  - id: 6464449c-0ab9-44eb-a605-4b7a867e1555
    intent: Change a worker's legal address
    question: How do I change a worker's legal address in Workforce Now?
  phrasing_ops: 1
  slug: adp-change-worker-legal-address-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker person marital status change management events.
  name: ADP Change Worker Marital Status API
  phrasing_intents:
  - id: ac023a04-af5c-4c0c-a9e3-b4356abc5ff6
    intent: Record a change in a worker's marital status
    question: How do I update an employee's marital status after they get married?
  - id: 80479a99-120d-4863-95d5-e755d7431af5
    intent: Get metadata for a marital status change event
    question: What metadata does a worker marital status change event carry?
  phrasing_ops: 2
  slug: adp-change-worker-marital-status-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker person military classification change management events.
  name: ADP Change Worker Military Classification API
  phrasing_intents:
  - id: ec766cfe-1c83-4164-97a3-51ef18f9bf0f
    intent: Get metadata for a military classification change event
    question: What metadata does a military classification change event carry?
  - id: b9260882-f502-408f-afd9-6abba3be0122
    intent: Record a change in a worker's military classification
    question: How do I report that a veteran worker's military classification changed?
  phrasing_ops: 2
  slug: adp-change-worker-military-classification-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker person military status change management events.
  name: ADP Change Worker Military Status API
  phrasing_intents:
  - id: 62e55096-9f7f-4645-93b7-98ea78085641
    intent: Get metadata for a military status change event
    question: What does the metadata for a military status change event look like?
  - id: ba171a9e-86b6-456b-9a73-d364bbba7abf
    intent: Record a worker's change in military status
    question: How do I record a veteran's military status change for a worker?
  phrasing_ops: 2
  slug: adp-change-worker-military-status-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker personal address management events
  name: ADP Change Worker Personal Address API
  phrasing_intents:
  - id: 40222107-8983-4e7a-b2af-5a0c8d3fb742
    intent: Change a worker's personal address
    question: How do I update an employee's home address and mailing address?
  phrasing_ops: 1
  slug: adp-change-worker-personal-address-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker personal communication email change management events.
  name: ADP Change Worker Personal Email API
  phrasing_intents:
  - id: 01616688-5568-4b35-9a69-19a094fd3717
    intent: Change a worker's personal email
    question: How does a worker change their own personal email address?
  phrasing_ops: 1
  slug: adp-change-worker-personal-email-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker personal communication fax change management events.
  name: ADP Change Worker Personal Fax API
  phrasing_intents:
  - id: 3dc2dcf4-4058-4573-a4d7-c49ecd2fb77e
    intent: Change a worker's personal fax number
    question: How do I submit a change to a worker's personal fax number in ADP Workforce Now?
  phrasing_ops: 1
  slug: adp-change-worker-personal-fax-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker personal communication landline change management events.
  name: ADP Change Worker Personal Landline API
  phrasing_intents:
  - id: 8d2d259d-519b-4229-bd84-b1e38b12aaa8
    intent: Change a worker's personal landline
    question: How does a worker update their personal landline number?
  phrasing_ops: 1
  slug: adp-change-worker-personal-landline-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker personal communication mobile change management events.
  name: ADP Change Worker Personal Mobile API
  phrasing_intents:
  - id: 2489dd92-2228-42ce-8edb-f3c44fdcd114
    intent: Change a worker's personal mobile number
    question: Can a worker update their own mobile phone number?
  phrasing_ops: 1
  slug: adp-change-worker-personal-mobile-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker personal communication pager change management events.
  name: ADP Change Worker Personal Pager API
  phrasing_intents:
  - id: c5de8d91-e119-41fe-b284-9f380ad0e260
    intent: Change a worker's personal pager number
    question: Can a worker submit a change to their own personal pager number?
  phrasing_ops: 1
  slug: adp-change-worker-personal-pager-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: An instance to capture the work assignment worker type change event.
  name: ADP Change Worker Type API
  phrasing_intents:
  - id: 4335aa62-7068-4ea8-bc0b-119935dbc9bb
    intent: Change a worker's worker type
    question: How do I change a worker's worker type?
  phrasing_ops: 1
  slug: adp-change-worker-type-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker compensation data APIs, e.g. pay history, regular and vairiable compensation details
  name: ADP Compensation Management API
  phrasing_intents:
  - id: a638ee8c-1f38-4d0c-b54c-42f90c14fffd
    intent: Update a worker's base remuneration
    question: How do I change a worker's salary or hourly rate?
  - id: a4bdb22e-d9ed-4f78-b9cf-74e2ca8ec1fe
    intent: Read base remuneration update metadata
    question: When was a worker's base pay last updated?
  - id: e10cd2d8-c8cb-4cc6-9803-b0f498059457
    intent: Create a worker's additional remuneration
    question: How do I add a bonus or commission to a worker?
  - id: 1c7e1eaa-6258-4751-966e-d3f28e49c096
    intent: Read a worker's additional remunerations
    question: What bonuses or commissions does a worker have?
  - id: 88505d88-9d17-486e-bcba-b224ff234dce
    intent: Update a worker's additional remunerations
    question: How do I change a worker's bonus or commission?
  - id: ce62769f-1b88-4b1b-b59a-c5698423df93
    intent: Read reportable benefit add/update metadata
    question: When were a worker's reportable benefits last added or changed?
  - id: 7cad475e-59cd-4615-84ca-4189a44b3ee2
    intent: Read additional remuneration add/update metadata
    question: When were a worker's bonuses or commissions last added or changed?
  - id: 9f87f9fe-b071-4110-848a-651ba9abf56a
    intent: Add a worker's reportable benefits
    question: How do I add a car or phone allowance to a worker?
  phrasing_ops: 10
  slug: adp-compensation-management-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: List all competencies
  name: ADP Competencies API
  phrasing_intents:
  - id: 5b6b44c5-d871-4c9f-bbcf-62af3f2b3235
    intent: List an associate's competencies
    question: What competencies does a given associate hold?
  - id: c468ade5-6600-4ca6-8d52-058636887f4e
    intent: Get competency metadata
    question: What competency metadata is available for an associate?
  - id: d5ef17c0-e2e5-4e72-90e2-40574a4bcc15
    intent: Get one associate competency
    question: How do I read a single competency for an associate?
  phrasing_ops: 3
  slug: adp-competencies-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Organization competency add management events.
  name: ADP Competency Add API
  phrasing_intents:
  - id: 05e229e0-df07-40c5-ac3e-8ddf10c3ddbd
    intent: Get the competency add event metadata
    question: What does the competency add event metadata contain?
  - id: 3438c21c-a427-43ce-b9fe-f3814dd6545b
    intent: Add a competency to an associate
    question: How do I add a new competency to an associate?
  phrasing_ops: 2
  slug: adp-competency-add-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Organization competency change management events.
  name: ADP Competency Change API
  phrasing_intents:
  - id: ac84f03e-2b97-4518-9fb7-f56341bfd75a
    intent: Get competency change event metadata
    question: What does the competency change event metadata contain?
  - id: b0e4848d-578e-4ff4-acb1-25e64a99e75d
    intent: Record a competency change for an associate
    question: How do I record that an associate's competency changed?
  phrasing_ops: 2
  slug: adp-competency-change-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Organization competency remove management events.
  name: ADP Competency Remove API
  phrasing_intents:
  - id: c1669f4c-c35b-4fd5-afd2-1bd9e8627f8e
    intent: Remove a competency from an associate
    question: How do I remove a skill or competency from an associate's profile?
  - id: 21c960fa-e8c2-4bb8-a961-fc6ff6907004
    intent: Get competency removal event metadata
    question: What does the competency removal event schema look like?
  phrasing_ops: 2
  slug: adp-competency-remove-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Work schedule copy day management events
  name: ADP Copy Schedule Day API
  phrasing_intents:
  - id: 8c24cf19-ec6e-4907-94b6-53c17bdff824
    intent: Copy a schedule day from one day to another
    question: How does a manager move all shifts from one day onto another in the same schedule?
  - id: 88d25b1c-5c0e-470d-b05c-5a602063d277
    intent: Get metadata for copying schedule days
    question: What does the schedule day copy event look like in the time events schema?
  phrasing_ops: 2
  slug: adp-copy-schedule-day-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Work schedule copy management events
  name: ADP Copy Work Schedule API
  phrasing_intents:
  - id: d2e334dd-2935-4423-ac9b-975e6de83372
    intent: Copy a work schedule to another employee
    question: Can a manager copy one employee's work schedule onto a different employee?
  - id: 9cf9c2f2-eace-48dd-99a1-f43e58b7ca72
    intent: Get work schedule copy event metadata
    question: What metadata does a work schedule copy event carry?
  phrasing_ops: 2
  slug: adp-copy-work-schedule-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: List all corporate contacts
  name: ADP Corporate Directory API
  phrasing_intents:
  - id: 2c062122-684c-49e2-a210-8b202b003a86
    intent: Get a corporate contact photo
    question: How do I download an employee's profile photo from the corporate directory?
  phrasing_ops: 1
  slug: adp-corporate-directory-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Corporate Groups data APIs
  name: ADP Corporate Groups Management API
  phrasing_intents:
  - id: bc3c3561-d1ae-4849-a04f-6c900cfb2196
    intent: Add a corporate group to a work assignment
    question: How do I add a corporate group to a worker's work assignment?
  - id: 60becb9d-9f51-49b4-a5c4-086c581625ec
    intent: Get metadata for corporate group add/update
    question: What corporate groups can I add to a work assignment?
  phrasing_ops: 2
  slug: adp-corporate-groups-management-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Validation Table - Cost Centers
  name: ADP Cost Centers API
  phrasing_intents:
  - id: 241c8033-89f3-4506-9471-c4f18c9bd9cf
    intent: Add a cost center code
    question: How do I add a new cost center code to the validation tables?
  - id: 58fb93f2-49d3-4cc5-8ae8-e7502b758077
    intent: List cost center codes
    question: What cost center codes are set up in our validation tables?
  phrasing_ops: 2
  slug: adp-cost-centers-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Manage deduction configurations (extended version)
  name: ADP Deduction Configuration Details API
  phrasing_intents:
  - id: e6d44d07-2c10-43c1-913b-2d67ab3ce72a
    intent: List deduction configurations
    question: Which deduction configurations are set up for my client?
  phrasing_ops: 1
  slug: adp-deduction-configuration-details-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Validation Table - Departments
  name: ADP Departments API
  phrasing_intents:
  - id: 549f5652-be12-473c-b97b-edfc95c51fbd
    intent: Add a department code to a validation table
    question: How do I add a new department code to the validation table?
  - id: dadec7d3-d60c-47da-9349-970d81feb07c
    intent: List department codes in a validation table
    question: What department codes are set up in my validation table?
  phrasing_ops: 2
  slug: adp-departments-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: APIs to manage dependents in the benefits domain
  name: ADP Dependents API
  phrasing_intents:
  - id: 8c5c07b8-3a60-491d-868d-2ffb6e97fc88
    intent: List an associate's dependents
    question: Which dependents are on an associate's benefits account?
  phrasing_ops: 1
  slug: adp-dependents-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Educational degree add management events.
  name: ADP Educational Degree Add API
  phrasing_intents:
  - id: a84e1371-ede5-40c5-a775-24575aa2f828
    intent: Add an associate's educational degree
    question: How do I record an associate's college degree in Talent Profile?
  - id: 7734a0cb-d379-4aff-9d88-969a2730b73c
    intent: Get educational degree add metadata
    question: What fields does the educational degree add event expect?
  phrasing_ops: 2
  slug: adp-educational-degree-add-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Educational degree change management events.
  name: ADP Educational Degree Change API
  phrasing_intents:
  - id: 002f0e7e-563a-4eaf-bda8-9ad742e151e0
    intent: Record an associate's educational degree change
    question: How do I record that an associate changed their educational degree?
  - id: d6bdc043-17a5-4eec-b8e8-b9a28cf9e921
    intent: Get educational degree change event metadata
    question: What metadata does an educational degree change event carry?
  phrasing_ops: 2
  slug: adp-educational-degree-change-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Educational degree remove management events.
  name: ADP Educational Degree Remove API
  phrasing_intents:
  - id: 2e34aa9a-88d2-4ee4-919c-4b5c5bdcc91b
    intent: Remove an associate's educational degree
    question: How do I remove a degree from an associate's profile?
  - id: 18fc03fc-a7df-4bcb-9274-40291a182e6a
    intent: Get educational degree removal event metadata
    question: What does the educational degree removal event look like?
  phrasing_ops: 2
  slug: adp-educational-degree-remove-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: List all educational degrees
  name: ADP Educational Degrees API
  phrasing_intents:
  - id: 45821e06-4214-4530-9863-c4a72004f6e0
    intent: Get educational degree metadata for an associate
    question: What does the educational degree metadata for an associate include?
  - id: 77ce9eab-5948-40f5-a728-50e45c5fa2ea
    intent: Get one educational degree for an associate
    question: How do I look up a single degree on an associate's record?
  - id: 483c4292-ce7a-4875-9fc0-8e90ac67d985
    intent: List an associate's educational degrees
    question: Which educational degrees does an associate have on file?
  phrasing_ops: 3
  slug: adp-educational-degrees-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Provide one or more employee benefits plans as per LIMRA WBEDX specification
  name: ADP External Benefit Plans API
  phrasing_intents:
  - id: 1d41d5e6-9f26-4de7-b38b-03e27730ad26
    intent: Create an external benefit plan
    question: How do I create a benefit plan through the external partner API?
  - id: a6730d23-589d-4680-954c-0d3a77e3a831
    intent: Confirm an external benefit plan
    question: How do I confirm a benefit plan I received from an external partner?
  phrasing_ops: 2
  slug: adp-external-benefit-plans-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Change worker general deduction instruction event management
  name: ADP General Deduction Instruction Change API
  phrasing_intents:
  - id: 3fe788ed-1c55-4813-ab94-5c29837d1493
    intent: Change a worker's general deduction instruction
    question: How do I change the deduction setup for an employee?
  - id: cb8a054d-9cf9-4a10-bc46-64600d8b8971
    intent: Get the change event for deduction instructions
    question: What does the change event for deduction instructions look like?
  phrasing_ops: 2
  slug: adp-general-deduction-instruction-change-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Start worker general deduction instruction event management
  name: ADP General Deduction Instruction Start API
  phrasing_intents:
  - id: ee8c9182-58e9-4bc2-937b-9d6796d29194
    intent: Get the start deduction instruction event
    question: What does the deduction instruction start event return?
  - id: 5b9c7e7c-84bd-44ad-b381-59be1e4478d8
    intent: Start a worker's general deduction instruction
    question: How do I start a general deduction instruction for a worker?
  phrasing_ops: 2
  slug: adp-general-deduction-instruction-start-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Stop worker general deduction instruction event management
  name: ADP General Deduction Instruction Stop API
  phrasing_intents:
  - id: de98161b-7e2a-4ace-af56-2372f91c4935
    intent: Get the stop deduction instruction event
    question: What does a stop deduction instruction event look like?
  - id: 6842e574-85a6-4cbc-9fba-9cfcca7eb8a8
    intent: Stop a worker's general deduction
    question: How do I stop a deduction that was set up for a worker?
  phrasing_ops: 2
  slug: adp-general-deduction-instruction-stop-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: General ledger document mamangement
  name: ADP General Ledger Documents API
  phrasing_intents:
  - id: df687442-6c0c-4a5d-ba55-9cf0523cf8d4
    intent: List general ledger documents
    question: Which general ledger documents are available for my organization?
  - id: dd041f41-f507-4371-85d9-11d5fe3702f7
    intent: Download a general ledger document
    question: How do I download one general ledger document by its ID?
  phrasing_ops: 2
  slug: adp-general-ledger-documents-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: List all job applications
  name: ADP Job Applications API
  phrasing_intents:
  - id: ab513f15-9bdb-4991-ad9d-c6a32b557dfb
    intent: Get one staffing job application
    question: How do I look up a single staffing job application by ID?
  - id: fa2ab202-5c9f-4587-8901-cb926f3b2324
    intent: List staffing job applications
    question: Which staffing job applications am I authorized to see?
  phrasing_ops: 2
  slug: adp-job-applications-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: List job requisitions
  name: ADP Job Requisitions API
  phrasing_intents:
  - id: d791abaf-8fc6-4568-bcf8-b643258c312c
    intent: Get one job requisition
    question: What does a single job requisition record contain?
  - id: c9f0500f-183c-493b-b569-eb2cf9daef81
    intent: List job requisitions
    question: Which job requisitions am I authorized to see?
  phrasing_ops: 2
  slug: adp-job-requisitions-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Validation Table - Jobs
  name: ADP Jobs API
  phrasing_intents:
  - id: 497e2edf-aa8f-45fa-92a1-1a8fe78f6ced
    intent: Get a job code from the Jobs validation table
    question: What does a specific job code in the Jobs validation table contain?
  - id: ff297ab3-89f6-40f5-825e-a156f50eb57e
    intent: Add a job code to the Jobs validation table
    question: How do I add a new job code to the Jobs validation table?
  phrasing_ops: 2
  slug: adp-jobs-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Labor Charge Code Mass Uploads
  name: ADP Labor Charge Code Uploads API
  phrasing_intents:
  - id: 8d102edc-cdec-44b0-9ca0-079b35918215
    intent: Get labor charge code field metadata
    question: Which labor charge code fields can I upload?
  - id: ffb4168c-ad0d-47ca-9a58-60cf36757f38
    intent: Check a labor charge code upload
    question: Has my labor charge code upload finished processing?
  - id: db5fa8dc-edb7-4b41-8be3-2915372ea3bd
    intent: Upload labor charge codes
    question: How do I upload labor charge codes?
  phrasing_ops: 3
  slug: adp-labor-charge-code-uploads-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Organization language add management events.
  name: ADP Language Add API
  phrasing_intents:
  - id: 09b1a4a1-7602-4867-b925-cb4b32ac16c6
    intent: Get the language add event metadata
    question: What does the language add event metadata contain?
  - id: 574ffd0b-fa55-482a-9543-8c2f0b505739
    intent: Add a language to an associate
    question: How do I record a new language a worker speaks?
  phrasing_ops: 2
  slug: adp-language-add-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Organization language change management events.
  name: ADP Language Change API
  phrasing_intents:
  - id: d5d3bdf0-d791-48b5-9a9d-936358632519
    intent: Get language change event metadata
    question: What metadata does the language change event carry?
  - id: 569f64f4-f256-4b5c-a3b1-4c3ae426b210
    intent: Record a language change for an associate
    question: How do I record that an associate changed their language?
  phrasing_ops: 2
  slug: adp-language-change-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Organization language remove management events.
  name: ADP Language Remove API
  phrasing_intents:
  - id: 12c346a0-fa89-4e7e-9130-9987e64f60ff
    intent: Get the language removal event metadata
    question: What does the language removal event metadata contain?
  - id: 4544f08e-fb3f-43b9-9e26-941fa6e66310
    intent: Remove an associate's language
    question: How do I remove a language from an associate's profile?
  phrasing_ops: 2
  slug: adp-language-remove-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: List all languages
  name: ADP Languages API
  phrasing_intents:
  - id: ca3c13cb-b29d-427c-86cd-5c33da66fd64
    intent: List an associate's languages
    question: Which languages does a given associate speak?
  - id: 59f624aa-640a-41c0-8069-476b8c5d9ef9
    intent: Get one language on an associate
    question: How do I look up a single language skill on a worker?
  - id: 79c44c43-beb8-4cce-9033-6dbe1fd6bc59
    intent: Get language metadata for an associate
    question: What language codes and labels can I use for an associate?
  - id: b19bc408-bd31-4e8e-b8bf-f4bba0519f97
    intent: Get language metadata for one skill
    question: What metadata is available for a single language skill on an associate?
  phrasing_ops: 4
  slug: adp-languages-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Organization license add management events.
  name: ADP License Add API
  phrasing_intents:
  - id: aa3f793a-dfa3-495b-9044-56518b2490bf
    intent: Get license add event metadata
    question: What does the license add event metadata contain?
  - id: a61208b1-eea9-4fc1-9416-2ffe687c1c15
    intent: Add an associate's license
    question: How do I record a new professional license for an associate?
  phrasing_ops: 2
  slug: adp-license-add-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Organization license change management events.
  name: ADP License Change API
  phrasing_intents:
  - id: cfe3c863-c7a6-4023-8eea-8947b09189e6
    intent: Report a change to an associate's license
    question: How do I record that an associate's license has changed?
  - id: caed45d1-17ef-4bd0-9277-8b6b91c620a3
    intent: Get license change event metadata
    question: What metadata does a license change event carry?
  phrasing_ops: 2
  slug: adp-license-change-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Organization license remove management events.
  name: ADP License Remove API
  phrasing_intents:
  - id: 11fcd51a-4933-42e9-84e1-c542c7cb32b5
    intent: Remove an associate's license
    question: How do I remove a license from an associate?
  - id: 0b1c66ef-37e4-4de1-a3bb-908d8eefa962
    intent: Get license removal event metadata
    question: What does the license removal event schema look like?
  phrasing_ops: 2
  slug: adp-license-remove-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: List all licenses
  name: ADP Licenses API
  phrasing_intents:
  - id: 1d82eca1-eeab-4035-85e6-f2e6df213e9f
    intent: Get meta for an associate license
    question: What does the meta record say about a license held by an associate?
  - id: 16ef2969-f421-4437-a448-ad294357b785
    intent: List licenses for an associate
    question: Which licenses does an associate hold?
  - id: ff0393aa-9e08-4dbc-9081-e7fac50d7af9
    intent: Get one license for an associate
    question: What are the details of a specific license an associate holds?
  - id: f7de60c6-bb4f-42e8-8db0-210ed4dd8677
    intent: Get license metadata for an associate
    question: What does the license metadata look like for an associate's profile?
  phrasing_ops: 4
  slug: adp-licenses-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker amount custom field management
  name: ADP Manage Worker Custom Amount API
  phrasing_intents:
  - id: 24838713-5ad8-433a-8391-d14374b201d6
    intent: Get metadata for a custom amount change event
    question: What does the metadata for a worker custom amount change event look like?
  - id: f374bee3-7fca-4c28-b74c-e1abf30b36ce
    intent: Record a worker custom amount change
    question: How does a worker change a custom amount field on their record?
  phrasing_ops: 2
  slug: adp-manage-worker-custom-amount-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker code custom field management
  name: ADP Manage Worker Custom Code API
  phrasing_intents:
  - id: a40225fa-32c8-420a-870d-07cd2fdb3acd
    intent: Send a worker custom code change event
    question: How do I send a custom code change for a worker?
  - id: 040a83ca-4a4e-44a7-8e98-08ce791edcdd
    intent: Get metadata for a worker custom code change event
    question: What does the worker custom code change event schema look like?
  phrasing_ops: 2
  slug: adp-manage-worker-custom-code-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker date custom field management
  name: ADP Manage Worker Custom Date API
  phrasing_intents:
  - id: 5cf41f4f-5230-4e4d-9daa-c8e6c30b4e3b
    intent: Get custom date change event metadata
    question: What does the custom date change event metadata contain?
  - id: cbd5304f-8f2f-4ac6-afa5-4d758e94d06d
    intent: Record a worker custom date change
    question: How does a worker record a change to a custom date field?
  phrasing_ops: 2
  slug: adp-manage-worker-custom-date-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker indicator custom field management
  name: ADP Manage Worker Custom Indicator API
  phrasing_intents:
  - id: 6444e570-d4b8-43f9-a40f-68c6936a3378
    intent: Record a worker custom indicator change
    question: How do I record that an employee changed a custom indicator field?
  - id: a824fcac-4794-4a95-b833-cf36ef8294a5
    intent: Get custom indicator change event metadata
    question: What metadata does a custom indicator change event carry?
  phrasing_ops: 2
  slug: adp-manage-worker-custom-indicator-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker number custom field management
  name: ADP Manage Worker Custom Number API
  phrasing_intents:
  - id: 7887d684-ee75-4bb9-961e-50294f0876e4
    intent: Submit a worker's custom number field change
    question: How do I record that a worker changed a custom field holding a number in ADP Workforce Now?
  - id: c6185358-beed-471d-b19f-bfb98afa4359
    intent: Get worker custom number change event metadata
    question: What metadata does a worker custom number change event carry?
  phrasing_ops: 2
  slug: adp-manage-worker-custom-number-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker string custom field management
  name: ADP Manage Worker Custom String API
  phrasing_intents:
  - id: 659cb98a-5c2b-4947-b9a8-589621176d34
    intent: Record a change to a worker's custom string field
    question: How do I record a change to a custom string field on a worker's record?
  - id: ca703a22-b627-4ee6-8452-f4644978b6e8
    intent: Get metadata for a custom string change event
    question: What metadata does a custom string field change event carry?
  phrasing_ops: 2
  slug: adp-manage-worker-custom-string-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Organization membership add management events.
  name: ADP Membership Add API
  phrasing_intents:
  - id: ce4d8dd6-fa4c-4248-93d5-0a783381f1a2
    intent: Send an add-membership event notification
    question: How do I send a notification that an associate's membership was added?
  - id: 64fce864-5ea9-40fd-978a-d025eff1a4bb
    intent: Get add-membership event metadata
    question: What metadata does the add-membership event need?
  - id: 91367470-6046-43aa-8278-0381d8afcf17
    intent: Add an associate's membership
    question: How do I add a membership to an associate's profile?
  phrasing_ops: 3
  slug: adp-membership-add-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Organization membership change management events.
  name: ADP Membership Change API
  phrasing_intents:
  - id: ee6ddc81-ebbd-433e-b173-c802b964934c
    intent: Send a membership change event notification
    question: How do I send an event notification when an associate joins or leaves an organization?
  - id: fb0a0116-55f7-4dc0-b0ce-508c77219784
    intent: Record an associate's membership change
    question: How do I record that an associate changed membership in an organization?
  - id: b309e7de-9959-44cc-9053-d1c4f8e96dbc
    intent: Get metadata for a membership change event
    question: What metadata is returned for a membership change event?
  phrasing_ops: 3
  slug: adp-membership-change-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Organization membership remove management events.
  name: ADP Membership Remove API
  phrasing_intents:
  - id: 1081ab64-a9b0-45b1-8792-0717a6c4c5e6
    intent: Get the remove-membership event metadata
    question: What does the remove-membership event metadata contain?
  - id: 10be8ea6-5679-4e9a-977e-54e98f68509c
    intent: Remove an associate's membership
    question: How do I remove an associate's membership from an organization?
  - id: e9b6c581-198f-46cd-913e-0f39ba6fe454
    intent: Send a membership removal notification
    question: How do I notify stakeholders that a membership was removed?
  phrasing_ops: 3
  slug: adp-membership-remove-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: List all memberships
  name: ADP Memberships API
  phrasing_intents:
  - id: d645b7fa-6c1a-4113-8f4b-4be12a2f40d7
    intent: Get one associate membership
    question: How do I look up a single professional membership held by an associate?
  - id: 20d291ee-66e2-4611-8bac-a98ad91cdf3a
    intent: Get metadata for one membership
    question: What metadata is available for a single associate membership?
  - id: 1b7a0547-aaa3-41cc-ba43-b4263abd0e06
    intent: List an associate's memberships
    question: Which professional memberships does an associate hold?
  - id: 539ebd67-15d2-47f7-9315-d4371a7653fb
    intent: Get metadata for all memberships
    question: What metadata is available for an associate's memberships?
  phrasing_ops: 4
  slug: adp-memberships-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: APIs to request the metadata to manage the corresponding valdiation table
  name: ADP Meta APIs API
  phrasing_intents:
  - id: 9217ada8-0a5f-438b-9b7a-38f68bc04ea8
    intent: Get meta for the Jobs validation table
    question: What does the Jobs validation table meta contain for my role?
  - id: 35716bd3-c89e-450f-b892-cda5d39feb1c
    intent: Get meta for any validation table
    question: What meta is available for all validation tables in Workforce Now?
  phrasing_ops: 2
  slug: adp-meta-apis-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Modify worker's assigned units, e.g. department, division, etc.
  name: ADP Modify Assigned Organizational Units API
  phrasing_intents:
  - id: 5a56cde5-e1c7-4dd9-bd8b-b0d5678d459c
    intent: Modify a worker's assigned organizational units
    question: How do I change the organizational units assigned to an employee?
  - id: 1836e437-c4d1-4052-ae8a-ee66b6b4adac
    intent: Get metadata for modifying assigned units
    question: What does the modify assigned units event look like before I send it?
  phrasing_ops: 2
  slug: adp-modify-assigned-organizational-units-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Modify a set of time entries
  name: ADP Modify Time Entries API
  phrasing_intents:
  - id: 9ac8f6cc-0cb7-4fe9-a90a-dd0d85fbfea6
    intent: Modify time entries for an employee position
    question: How do I upload changes to an employee's time entries in ADP?
  phrasing_ops: 1
  slug: adp-modify-time-entries-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Modify a set of time off balances
  name: ADP Modify Time Off Balances API
  phrasing_intents:
  - id: 1389a296-ed07-4683-a02d-72cfd9861620
    intent: Get metadata for the time off balances modify event
    question: What metadata does the time off balances modify event publish?
  - id: 0beb2f86-ef24-4ddd-b831-667b0d7fedd3
    intent: Modify time off balances
    question: How do I adjust an employee's time off balance?
  phrasing_ops: 2
  slug: adp-modify-time-off-balances-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Modify work assignment details
  name: ADP Modify Work Assignment API
  phrasing_intents:
  - id: 5c3b1946-8403-4011-876b-d572d7f938e2
    intent: Modify a worker's job title or function
    question: How do I change a worker's job title or job function?
  - id: b451d2d2-c440-423a-97a8-4012fb88d6cc
    intent: Get metadata for modifying work assignments
    question: What fields can I modify on a worker's work assignment?
  phrasing_ops: 2
  slug: adp-modify-work-assignment-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Modify the details of the worker's supervisors
  name: ADP Modify Worker Reports To API
  phrasing_intents:
  - id: 6600eea1-9cb6-453b-8401-7c0c2ae376d8
    intent: Get the modify worker reports-to event metadata
    question: What does the worker reports-to modify event metadata contain?
  - id: 5b5eec90-f484-4d13-b334-5ae6fe87734c
    intent: Change who a worker reports to
    question: How do I change who an employee reports to?
  phrasing_ops: 2
  slug: adp-modify-worker-reports-to-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: APIs to obtain the applicant onboarding APIs metadata
  name: ADP Onboarding API Metadata API
  phrasing_intents:
  - id: de9a8c8b-fb90-4737-b068-ff96b2cc3283
    intent: Get metadata for new applicant onboarding
    question: What metadata do I need to start a new applicant onboarding?
  phrasing_ops: 1
  slug: adp-onboarding-api-metadata-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: APIs to manage the applicant onboarding process
  name: ADP Onboarding Process Management API
  phrasing_intents:
  - id: c2fe03be-a3ba-470a-88fe-ec02b2216905
    intent: Start an applicant onboarding process
    question: How do I kick off onboarding for a new hire?
  phrasing_ops: 1
  slug: adp-onboarding-process-management-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: List Time Off Requests
  name: ADP Paid Time Off - Requests API
  phrasing_intents:
  - id: 647e8a1a-602c-4639-8512-74ee148c1954
    intent: Cancel a paid time off request
    question: How do I cancel a paid time off request a worker already submitted?
  - id: 9a71bd46-49bf-4c8f-a88a-d98591b556d7
    intent: Get a worker's paid time off balances
    question: How many paid time off hours does a worker have left?
  - id: 2795816c-4161-4743-9919-8b98a1fa7d1a
    intent: Get paid time off configurations
    question: What paid time off configurations apply to an associate?
  - id: 282fb8d5-4746-4857-9432-e59524acc578
    intent: List a worker's paid time off requests
    question: What paid time off requests has a worker submitted?
  - id: f0010334-0978-41c5-9eef-837cc9350ccb
    intent: Request paid time off
    question: How do I request paid time off for an associate?
  phrasing_ops: 5
  slug: adp-paid-time-off-requests-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Modify pay data input event management
  name: ADP Pay Data Input Modify API
  phrasing_intents:
  - id: 1616325c-2826-44d6-876b-a806a99700a5
    intent: Modify pay data input
    question: How do I change earnings or deductions in a payroll batch?
  - id: f149b8b5-443d-484f-9c04-a60da170f90a
    intent: Get pay data input metadata
    question: What does the pay data input modify event expect?
  phrasing_ops: 2
  slug: adp-pay-data-input-modify-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: List all pay distributions
  name: ADP Pay Distributions API
  phrasing_intents:
  - id: ade9efcb-49b5-4af3-b3ba-eab61ff077f7
    intent: List an employee's direct deposit distributions
    question: How do I see how an employee's pay is split between accounts?
  - id: 555388d7-3bad-47b8-be4e-21aab1d429fa
    intent: Get one direct deposit distribution
    question: What accounts and amounts does one specific pay distribution use?
  phrasing_ops: 2
  slug: adp-pay-distributions-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: List worker pay statements
  name: ADP Pay Statements API
  phrasing_intents:
  - id: 5f32da43-e14c-4690-b147-359ed5d5ef9b
    intent: Get a client-specific pay statement image
    question: How do I download a client-specific pay statement as a PDF image?
  - id: f4f4fd27-1035-42a0-b8eb-802667e6385b
    intent: Get a client-specific pay statement
    question: What are the gross, net and year-to-date amounts on a client-specific pay statement?
  - id: 880a38af-1ece-4606-b028-6d7d319e2ec9
    intent: List a worker's client-specific pay statements
    question: What were the last few pay dates for a worker?
  phrasing_ops: 3
  slug: adp-pay-statements-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Custom codelists applicable to the WFN APIs across payroll management features
  name: ADP Payroll Codelists API
  phrasing_intents:
  - id: 9dc55d26-8b3b-4a26-beb8-7895823894cb
    intent: Get WFN payroll instruction codes (v4)
    question: What codes can I use for payroll instruction management in WFN?
  - id: 10046edd-d049-4c19-b7a7-a8aad1002c83
    intent: List payroll instruction management codes
    question: What values can I pass for payroll instruction management on WFN?
  phrasing_ops: 2
  slug: adp-payroll-codelists-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Retrieve the list of pay periods for pay groups
  name: ADP Payroll Group Pay Periods API
  phrasing_intents:
  - id: 9a9692cc-1066-44f9-8ec8-a4fcac04495c
    intent: List pay schedules for payroll groups
    question: Which pay schedules and pay periods exist across our payroll groups?
  - id: 368fa69a-f69e-4b9f-9aa3-33b8fdd02a7f
    intent: List pay periods for one payroll group
    question: What pay periods are in a specific payroll group?
  phrasing_ops: 2
  slug: adp-payroll-group-pay-periods-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Output payment allocations of individual payroll items
  name: ADP Payroll Output - Associate Payment Allocations API
  phrasing_intents:
  - id: dee7a55d-f1a1-40c9-be21-f11bb243680c
    intent: Get statutory deduction allocations for a payroll
    question: How do I see the statutory deductions taken from an associate's paycheck?
  - id: 051b75d6-39b0-47c0-adf2-103a7da4288c
    intent: List non-statutory deduction allocations for a payroll
    question: How do I see the non-statutory deduction allocations on a single payroll run?
  - id: e25e5bcc-8fdf-48bf-9ba2-6777258c7b71
    intent: Get earning allocations for a payroll
    question: How much did an associate earn on a given payroll output?
  - id: e8cd454f-497f-497e-9bbf-59b7ba613345
    intent: Get reportable earnings and benefits allocations
    question: Which earnings and benefits on a payroll are reportable to the government?
  phrasing_ops: 4
  slug: adp-payroll-output-associate-payment-allocations-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Output summaries of individual payroll items, e.g. earnings, deductions, etc.
  name: ADP Payroll Output - Associate Payment Summaries API
  phrasing_intents:
  - id: ebe7fa5e-f7b4-4f18-acfa-52a91f8dc9aa
    intent: Get non-statutory deduction summary for a payroll
    question: What non-statutory deductions were taken from an associate's paycheck in a payroll run?
  - id: 84300f8e-2c06-4469-859d-4db7704f17b3
    intent: Get statutory deductions for a payroll output
    question: What mandatory statutory withholdings were taken out on a given payroll run?
  - id: c77f7daf-22b2-4b8c-b10b-7fdad1e10b9c
    intent: Get reportable earnings and benefits summary
    question: Which earnings and benefits are reportable to the government on a payroll run?
  - id: f8cc0b03-5638-4ae2-ac60-88764ca2d25f
    intent: Get earnings summary for a payroll
    question: What were the gross and net earnings for an associate on a payroll run?
  phrasing_ops: 4
  slug: adp-payroll-output-associate-payment-summaries-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker payroll outputs - complete details
  name: ADP Payroll Outputs API
  phrasing_intents:
  - id: e228fbee-847b-4704-aa65-ae01b69f21e2
    intent: Get one payroll output by ID
    question: How do I look up a single completed payroll run by its output ID?
  - id: a4be6d02-ebe9-4c20-bc34-f80631735607
    intent: List payroll outputs
    question: Which payroll runs has my organization completed?
  - id: 9780791c-1df6-4665-97f6-69d868597f74
    intent: List employment verification payroll outputs
    question: Can I get payroll output summaries for employment verification?
  - id: listPayrollOutputs
    intent: List payroll output summaries
    question: What payroll runs have been completed, with totals and period dates?
  - id: getPayrollOutput
    intent: Retrieve full details of a payroll run
    question: What totals and pay period dates are in one specific payroll run's output?
  - id: getPayrollWorkerOutputs
    intent: Get worker pay statement data for a payroll run
    question: Can I pull individual worker pay statements for a payroll run?
  phrasing_ops: 6
  slug: adp-payroll-outputs-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Validation Table -Person Custom Fields
  name: ADP Person Custom Fields API
  phrasing_intents:
  - id: baba45b0-9bf8-41c5-bdbf-d930d517b44a
    intent: Get a person custom field record
    question: What are the details of one person custom field in the validation table?
  - id: e852dfba-0983-4d90-828b-b693bb641bd4
    intent: List person custom fields
    question: Which person custom fields are set up in the validation table?
  phrasing_ops: 2
  slug: adp-person-custom-fields-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: List all personal contacts
  name: ADP Personal Contacts API
  phrasing_intents:
  - id: 02260289-3081-475a-a495-d05b7dac93fa
    intent: Get personal contact metadata
    question: What does the personal contact metadata endpoint return?
  - id: 35bacf54-d51f-4fab-8cd8-4526accce7f1
    intent: List an associate's personal contacts
    question: Who are an associate's emergency contacts?
  - id: 09993a86-70f5-4543-83aa-6f1a32c64d38
    intent: Get one personal contact
    question: How do I look up a single emergency contact by ID?
  phrasing_ops: 3
  slug: adp-personal-contacts-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Work assignment data APIs, e.g. business communication, employment custom fields, etc.
  name: ADP Position Data Management API
  phrasing_intents:
  - id: bfc3e27b-7f49-4daa-b0ab-751d51576f5a
    intent: Update a worker's work dates
    question: How do I change the start and end dates on a worker's work assignment?
  - id: cb6150c7-47d0-41f5-8adb-3298dbb02755
    intent: Make an assignment the worker's primary one
    question: How do I make one of a worker's assignments their primary assignment?
  - id: b2e4f8a1-3c7d-4e9b-a5f2-8d1c6e0b4a37
    intent: Read a worker's work schedule
    question: What scheduled hours and pay cycle does a worker have on a given assignment?
  - id: c9f3a2e7-5d8b-4f1c-b6e4-2a0d7c9f5e83
    intent: Update a worker's work schedule
    question: How do I change a worker's scheduled hours or pay cycle on an assignment?
  - id: d7a6c1b9-4e2f-4a8d-9c3b-6f5e1d2a0b74
    intent: Read work schedule field constraints
    question: What field-level constraints and display rules apply when updating a work schedule?
  phrasing_ops: 5
  slug: adp-position-data-management-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: This API supports the processing of a collection data collection entries from 1 to Many data collection terminals (i.e. Time Clock).
  name: ADP Process Data Collection Entries API
  phrasing_intents:
  - id: ecc32a68-e5a2-4f73-9ff1-fdc567fc9e76
    intent: Process a data collection event
    question: How do I process a data collection event instance?
  - id: f87f7e5d-d646-4fe7-ba14-48f0b391cd25
    intent: Get a data collection entries event instance
    question: What is the status of a data collection entries event instance?
  phrasing_ops: 2
  slug: adp-process-data-collection-entries-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: APIs to manage the questionnaire defintions
  name: ADP Questionnaire Management API
  phrasing_intents:
  - id: 259e8241-7309-4f7c-aac3-f1af2b149c6f
    intent: Get a recruiting questionnaire
    question: How do I read the questions and answers in a recruiting questionnaire?
  phrasing_ops: 1
  slug: adp-questionnaire-management-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker read management events.
  name: ADP Read Worker API
  phrasing_intents:
  - id: cc1c5b36-1562-49e3-94ed-8b18e81f014c
    intent: Read worker event metadata
    question: What does the worker read event metadata endpoint return?
  - id: 52dff6cc-ad24-4edf-817a-651da2f65744
    intent: Read a worker's record
    question: How do I read a worker's record from Workforce Now?
  phrasing_ops: 2
  slug: adp-read-worker-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Recognition add management events.
  name: ADP Recognition Add API
  phrasing_intents:
  - id: a34cf60e-537b-4c1e-ae43-80778420e707
    intent: Get the add-recognition event metadata
    question: What does the add-recognition event need before I can add a recognition?
  - id: d9a9241f-aa42-456f-880a-7ae7c6cee413
    intent: Add an associate recognition
    question: How do I add a recognition for an associate?
  phrasing_ops: 2
  slug: adp-recognition-add-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Recognition change management events.
  name: ADP Recognition Change API
  phrasing_intents:
  - id: f3874b25-f1f9-4149-8fef-1b7a0e83b25e
    intent: Get recognition change event metadata
    question: What does the recognition change event metadata contain?
  - id: 8203e1b0-9f17-46e5-b1ae-f48d6fc5cf2e
    intent: Record a recognition change event
    question: How do I record that an associate's recognition changed?
  phrasing_ops: 2
  slug: adp-recognition-change-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Recognition remove management events.
  name: ADP Recognition Remove API
  phrasing_intents:
  - id: bdc6f40d-151f-407b-b142-d68e0180abce
    intent: Remove a recognition from an associate
    question: How do I take a recognition away from an associate?
  - id: 94eae8ba-a98f-49b1-bcfe-82666f3177d8
    intent: Get the remove-recognition event metadata
    question: What does the remove-recognition event look like?
  phrasing_ops: 2
  slug: adp-recognition-remove-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: List all recognitions
  name: ADP Recognitions API
  phrasing_intents:
  - id: 2995fb9d-2fae-4011-bf90-226f416ee667
    intent: Get meta for associate recognitions
    question: What does the recognition meta endpoint return for an associate?
  - id: 3d90a725-ab1a-436c-aeaa-1d592d8deadf
    intent: List an associate's recognitions
    question: Which awards and recognitions has an associate received?
  phrasing_ops: 2
  slug: adp-recognitions-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker rehire management events.
  name: ADP Rehire Worker API
  phrasing_intents:
  - id: f3355703-f654-47ee-a98a-f67b74c4b364
    intent: Rehire a former employee
    question: How do I bring back an employee who left my company?
  - id: df6fbf20-b396-4db9-b76c-cd7bbd2bef8b
    intent: Get rehire event metadata
    question: What does a rehire event look like in the HR events stream?
  phrasing_ops: 2
  slug: adp-rehire-worker-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: A worker additional remuneration remove management
  name: ADP Remove Additional Remuneration API
  phrasing_intents:
  - id: 10537f8d-d4bb-492f-a6ea-9d755316ef78
    intent: Remove a worker's additional remuneration
    question: How do I take a bonus or commission off a worker's pay?
  - id: 32df617c-3942-4bad-94e8-72dc0da52402
    intent: Get metadata for removing additional remuneration
    question: What does the additional remuneration removal event need?
  phrasing_ops: 2
  slug: adp-remove-additional-remuneration-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker personal contact remove management events.
  name: ADP Remove Personal Contact API
  phrasing_intents:
  - id: 724298ae-22df-4cc9-8f9a-605cd3392184
    intent: Get the remove personal contact event
    question: What does the remove personal contact event return?
  - id: 5f3ca1ce-743b-469d-b9c4-e8d2464f4563
    intent: Remove a worker's personal contact
    question: How does a worker remove an emergency contact?
  phrasing_ops: 2
  slug: adp-remove-personal-contact-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Work schedule day removal management events
  name: ADP Remove Schedule Day API
  phrasing_intents:
  - id: 6018baf5-e56d-48c0-8085-68c78e598d39
    intent: Remove a day from an employee's schedule
    question: Can a manager remove one day from an employee's schedule?
  - id: 00e7c35d-e9d5-417f-a81b-3167465ccb65
    intent: Get metadata for removing a schedule day
    question: What does the remove-schedule-day event look like before I send it?
  phrasing_ops: 2
  slug: adp-remove-schedule-day-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Work schedule remove management events
  name: ADP Remove Work Schedule API
  phrasing_intents:
  - id: 7f60a0d4-7175-47cd-a427-fc1c24b7e422
    intent: Get work schedule removal metadata
    question: What does the work schedule removal event metadata contain?
  - id: 9fa44618-96ff-4196-b69c-1fbb1b0c9732
    intent: Remove an employee's work schedule
    question: How does a manager remove an employee's existing work schedule?
  phrasing_ops: 2
  slug: adp-remove-work-schedule-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker business communication email remove management events.
  name: ADP Remove Worker Business Email API
  phrasing_intents:
  - id: e4574717-e61d-4f59-9711-d4b9fb6e7c2a
    intent: Remove a worker's business email
    question: How do I remove a worker's business email address?
  phrasing_ops: 1
  slug: adp-remove-worker-business-email-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker business communication fax remove management events.
  name: ADP Remove Worker Business Fax API
  phrasing_intents:
  - id: 21a75031-1b6b-4401-9d1b-17a6f3f16a4e
    intent: Remove a worker's business fax number
    question: How do I remove a business fax number from a worker's profile?
  phrasing_ops: 1
  slug: adp-remove-worker-business-fax-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker business communication landline remove management events.
  name: ADP Remove Worker Business Landline API
  phrasing_intents:
  - id: f05ee622-3c1d-4d9b-b92f-b19a236fae8f
    intent: Remove a worker's business landline
    question: How do I remove a business landline from a worker's profile?
  phrasing_ops: 1
  slug: adp-remove-worker-business-landline-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker business communication mobile remove management events.
  name: ADP Remove Worker Business Mobile API
  phrasing_intents:
  - id: b218fd15-8df6-4a44-ba94-97c0a8c336b9
    intent: Remove a worker's business mobile number
    question: How does an associate remove their own business mobile number?
  phrasing_ops: 1
  slug: adp-remove-worker-business-mobile-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker business communication pager remove management events.
  name: ADP Remove Worker Business Pager API
  phrasing_intents:
  - id: 772c2463-9f74-41f1-a73d-372d2ff542c0
    intent: Remove a worker's business pager number
    question: How does a worker remove their business pager number?
  phrasing_ops: 1
  slug: adp-remove-worker-business-pager-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker legal address remove management events
  name: ADP Remove Worker Legal Address API
  phrasing_intents:
  - id: 176685fd-03f1-4333-958f-fcec05ef627a
    intent: Remove a worker's legal address
    question: How do I remove a worker's legal address from Workforce Now?
  phrasing_ops: 1
  slug: adp-remove-worker-legal-address-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker personal address remove management events
  name: ADP Remove Worker Personal Address API
  phrasing_intents:
  - id: e955c2f0-de57-4a08-b201-af2afa6c7236
    intent: Remove a worker's personal address
    question: Can a worker remove their own personal address from Workforce Now?
  phrasing_ops: 1
  slug: adp-remove-worker-personal-address-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker personal communication email remove management events.
  name: ADP Remove Worker Personal Email API
  phrasing_intents:
  - id: db880d66-662c-492c-b03f-6318f1a67adc
    intent: Remove a worker's personal email
    question: How does a worker remove their own personal email address?
  phrasing_ops: 1
  slug: adp-remove-worker-personal-email-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker personal communication fax remove management events.
  name: ADP Remove Worker Personal Fax API
  phrasing_intents:
  - id: eb54a19f-c4e2-46a4-9f9e-bc511c4f4c58
    intent: Remove a worker's personal fax number
    question: How does a worker remove their own personal fax number?
  phrasing_ops: 1
  slug: adp-remove-worker-personal-fax-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker personal communication landline remove management events.
  name: ADP Remove Worker Personal Landline API
  phrasing_intents:
  - id: 5e0ec52f-a3b5-45db-a04e-9684d357949c
    intent: Remove a worker's personal landline
    question: How does a worker remove their own personal landline number?
  phrasing_ops: 1
  slug: adp-remove-worker-personal-landline-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker personal communication mobile remove management events.
  name: ADP Remove Worker Personal Mobile API
  phrasing_intents:
  - id: eec48c29-3d80-41e8-ae89-dfa6d9b53bd8
    intent: Remove a worker's personal mobile number
    question: How does a worker remove their own personal mobile number?
  phrasing_ops: 1
  slug: adp-remove-worker-personal-mobile-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker personal communication pager remove management events.
  name: ADP Remove Worker Personal Pager API
  phrasing_intents:
  - id: 7daa2d7f-2592-4f98-8567-9f153b6c344f
    intent: Remove a worker's personal pager number
    question: How does a worker remove their own pager number?
  - id: c6636451-473b-459a-8091-cba4d7f0e8ee
    intent: Get metadata for removing a worker's pager
    question: What does the worker pager removal event need?
  phrasing_ops: 2
  slug: adp-remove-worker-personal-pager-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker leave of absence management events.
  name: ADP Request Leave Of Absence API
  phrasing_intents:
  - id: 791b6c0a-f1d0-4fb4-8301-2532933ce4a1
    intent: Get leave-of-absence event metadata
    question: What metadata does a leave-of-absence event carry?
  - id: 49fe5d30-ac90-43e6-8468-ed0caf35c2d3
    intent: Request a leave of absence
    question: How do I request a leave of absence for an employee?
  phrasing_ops: 2
  slug: adp-request-leave-of-absence-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Worker return from leave of absence management events.
  name: ADP Request Return From Leave Of Absence API
  phrasing_intents:
  - id: 1ac19fb3-fee5-4fb0-a4f5-c79196800696
    intent: Request returning from leave of absence
    question: How do I record that an employee is returning from leave?
  - id: 8ad1dd5d-6e9a-4cf8-ada0-f43ff63ab548
    intent: Get return-from-leave event metadata
    question: What metadata does a return-from-leave event carry?
  phrasing_ops: 2
  slug: adp-request-return-from-leave-of-absence-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: An instance to capture a review event when an associate adds a new membership
  name: ADP Review Add Membership API
  phrasing_intents:
  - id: 7c66fd1c-927d-45ba-b194-98782916bc40
    intent: Review a membership add request
    question: How do I review a request to add a membership for an associate?
  - id: 470cd203-830d-415a-a3ff-d77702d09401
    intent: Get metadata for a membership add review
    question: What metadata is returned for a membership add review?
  - id: 88779903-0d9f-428f-b0e2-77cd89701b58
    intent: Notify of a membership add review event
    question: How do I notify that a membership add review occurred?
  phrasing_ops: 3
  slug: adp-review-add-membership-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: An instance to capture a review event when an associate changes a new membership
  name: ADP Review Change Membership API
  phrasing_intents:
  - id: ae8e6d84-a6d2-428f-9b87-cbb078547f34
    intent: Send a change membership review event notification
    question: How do I send an event notification when an associate's membership change is reviewed?
  - id: 6bb8755c-0948-4161-af42-73e648f2341a
    intent: Review an associate's membership change
    question: How do I review a membership change request for an associate?
  - id: facdfa9b-2ec1-40c2-98cc-c5a0855719cf
    intent: Get metadata for a membership change review
    question: What metadata is available for a membership change review?
  phrasing_ops: 3
  slug: adp-review-change-membership-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: An instance to capture a review event when an associate removes a new membership
  name: ADP Review Remove Membership API
  phrasing_intents:
  - id: 3250c50c-2d37-4e3e-b7b7-6b7e9613826f
    intent: Get the remove-membership review event metadata
    question: What does an associate membership removal review event need before it can proceed?
  - id: 024b5f1a-4593-4b2d-89e9-20b1c07669cc
    intent: Request to remove an associate's membership
    question: How do I start a review to remove an associate's membership?
  - id: 81599c64-7b94-44be-998b-3952d3c22f2b
    intent: Send a membership removal review event notification
    question: How do I notify talent that a membership removal review happened?
  phrasing_ops: 3
  slug: adp-review-remove-membership-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: APIs to retrieve statutory policies with applicable ADP codes and statutory data
  name: ADP Tax Policy Eligibility Solutions API
  phrasing_intents:
  - id: 897ff391-d33b-4e5f-a111-fff989362d9b
    intent: Retrieve statutory tax policies for addresses
    question: How do I find out which statutory tax policies apply to a workplace address?
  phrasing_ops: 1
  slug: adp-tax-policy-eligibility-solutions-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Get a worker's team's timecards. That is all the time cards for the worker's team members. The worker is identified by workers/{associateOID}
  name: ADP Team Time Cards API
  phrasing_intents:
  - id: 60adf481-ff04-48ef-bf76-f84dcf2fc503
    intent: Get a manager's team's time cards
    question: How do I pull time cards for everyone on a manager's team?
  phrasing_ops: 1
  slug: adp-team-time-cards-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Terminate work assignment details
  name: ADP Terminate Work Assignment API
  phrasing_intents:
  - id: 9b1be338-a34e-4ae2-8255-f7ae20aec06d
    intent: Terminate a worker's work assignment
    question: How do I end a worker's job title and job function assignment?
  phrasing_ops: 1
  slug: adp-terminate-work-assignment-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: APIs to manage the change of a US tax profile federal income tax instruction
  name: ADP US Federal Tax Profile - Change Federal Income Tax Instruction API
  phrasing_intents:
  - id: a085b482-090b-4d76-82f5-69b285f235ca
    intent: Change a federal income tax instruction
    question: How do I change an employee's federal income tax instruction?
  - id: 17478ca9-5584-4452-9225-04fe62310113
    intent: Get federal income tax change event metadata
    question: What does the federal income tax change event metadata look like?
  phrasing_ops: 2
  slug: adp-us-federal-tax-profile-change-federal-income-tax-instruction-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: APIs to manage the addition of a US tax profile local income tax instruction
  name: ADP US Local Tax Profile - Add Local Income Tax Instruction API
  phrasing_intents:
  - id: 7702fba4-1c78-471c-a5b1-8ddc0ad65c13
    intent: Get local income tax instruction metadata
    question: What does a local income tax instruction event look like before I add it?
  - id: 1c845c87-7593-44f9-bd4d-f46e622b51d8
    intent: Add a local income tax instruction
    question: How do I add a local income tax instruction to a US tax profile?
  phrasing_ops: 2
  slug: adp-us-local-tax-profile-add-local-income-tax-instruction-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Details of the US local tax profile
  name: ADP US Local Tax Profile API
  phrasing_intents:
  - id: 9db71395-2aae-4985-b67d-c33e5db7c810
    intent: Get a worker's US local tax profile
    question: What local tax profile is a US worker enrolled in?
  phrasing_ops: 1
  slug: adp-us-local-tax-profile-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: APIs to manage the change of a US tax profile local income tax instruction
  name: ADP US Local Tax Profile - Change Local Income Tax Instruction API
  phrasing_intents:
  - id: 4fa858e7-b1a4-402b-97cf-85c39c940c52
    intent: Change a local income tax instruction
    question: How do I change an employee's local income tax instruction?
  - id: d501fd06-eb59-4022-a14b-c57a9f29fd69
    intent: Get local income tax change event metadata
    question: What metadata does a local income tax change event carry?
  phrasing_ops: 2
  slug: adp-us-local-tax-profile-change-local-income-tax-instruction-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: APIs to manage the change of a US tax profile local income tax instruction
  name: ADP US Local Tax Profile - Remove Local Income Tax Instruction API
  phrasing_intents:
  - id: dfe2e3e6-1924-4c2a-a84e-54c3e895ec49
    intent: Remove a local income tax instruction from a US tax profile
    question: How do I remove a local income tax instruction from a US tax profile?
  - id: 94c63176-3b2c-4ecf-b804-305cd5e44cb6
    intent: Get metadata for removing a local income tax instruction
    question: What does the remove local income tax instruction event metadata contain?
  phrasing_ops: 2
  slug: adp-us-local-tax-profile-remove-local-income-tax-instruction-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: APIs to manage the addition of a US tax profile state income tax instruction
  name: ADP US State Tax Profile - Add State Income Tax Instruction API
  phrasing_intents:
  - id: e9e17835-005b-4555-91e7-e5f03838cb9c
    intent: Add a state income tax instruction to a worker
    question: How do I add a state income tax withholding instruction for a worker?
  - id: 62fc3ab7-fa4d-49d2-9fd9-07c3a0f9f9db
    intent: Get the state income tax instruction add event
    question: What does the state income tax instruction add event look like?
  phrasing_ops: 2
  slug: adp-us-state-tax-profile-add-state-income-tax-instruction-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Details of the US State tax profile
  name: ADP US State Tax Profile API
  phrasing_intents:
  - id: 9db3cc85-7d2a-4459-8a99-0ae06529ce4e
    intent: Get a worker's US state tax profile
    question: What state tax withholding does a worker have on file?
  phrasing_ops: 1
  slug: adp-us-state-tax-profile-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: APIs to manage the change of a US tax profile state income tax instruction
  name: ADP US State Tax Profile - Change State Income Tax Instruction API
  phrasing_intents:
  - id: 9b9b30c2-6c4d-4294-b428-d2f48d9840ae
    intent: Change a worker's state income tax instruction
    question: How do I change a worker's state income tax withholding instruction?
  - id: 01f58827-dcf8-481b-9f73-1177c1610553
    intent: Get state income tax instruction change metadata
    question: What does the state income tax instruction change event look like?
  phrasing_ops: 2
  slug: adp-us-state-tax-profile-change-state-income-tax-instruction-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: List all US tax profiles (Federal, State and Local)
  name: ADP US Tax Profiles API
  phrasing_intents:
  - id: 1d035775-5fa6-4a6a-8764-83acbe83cfc8
    intent: List a worker's US tax profiles
    question: What US tax profiles are set up for a worker?
  phrasing_ops: 1
  slug: adp-us-tax-profiles-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Import Schedules for multiple employees
  name: ADP Work Schedule Entry Uploads API
  phrasing_intents:
  - id: a3f56fcb-8125-4c1f-bba9-b45bd2494bb1
    intent: Upload work schedule entries
    question: How do I upload a batch of work schedule entries for my employees?
  - id: 9d2dca88-786c-4577-91e8-0d42431c31b8
    intent: Check a work schedule entry upload
    question: Has my work schedule entry upload finished processing?
  phrasing_ops: 2
  slug: adp-work-schedule-entry-uploads-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: List all work schedules
  name: ADP Work Schedules API
  phrasing_intents:
  - id: 6b8ee769-74d2-4741-b286-ea03f36cd197
    intent: List team work schedules (deprecated)
    question: Can I still list team work schedules with the older deprecated endpoint?
  - id: 90a8113c-bbb3-4723-a6e8-ca54c23093fb
    intent: List a worker's work schedules
    question: What work schedules are set for a specific employee?
  phrasing_ops: 2
  slug: adp-work-schedules-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Validation Table Worker Custom Fields
  name: ADP Worker Custom Fields API
  phrasing_intents:
  - id: 459f75ae-eeda-433f-998f-a7b7b1b7c3b0
    intent: List worker custom fields
    question: What custom fields are defined for worker records?
  - id: 99dc8cd0-d392-433b-9215-bbe8d6d3a308
    intent: Get a worker custom field
    question: What are the details of one worker custom field?
  phrasing_ops: 2
  slug: adp-worker-custom-fields-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: List all worker demographics
  name: ADP Worker Demographics API
  phrasing_intents:
  - id: a8916e30-0b89-4dc7-b997-8d9fb20a2eb3
    intent: Get worker demographics metadata
    question: What worker demographic fields are available to my app?
  - id: bacd4442-7e96-4048-b08c-53bfc68afbcb
    intent: List worker demographics
    question: What demographic data is available for all workers in my organization?
  - id: f8c35994-9a9a-4d73-8707-e6dec08c7114
    intent: Get one worker's demographics
    question: What demographic data is on file for a specific worker?
  phrasing_ops: 3
  slug: adp-worker-demographics-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: APIs to retrieve worker images, e.g profile photo or background
  name: ADP Worker Images API
  phrasing_intents:
  - id: 9d4c0a76-aec3-43ec-912e-f9b029d1e5a5
    intent: Get a worker's profile photo
    question: Can I fetch a worker's profile picture for display?
  phrasing_ops: 1
  slug: adp-worker-images-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Retrieve worker leaves details
  name: ADP Worker Leaves API
  phrasing_intents:
  - id: dd5a01cc-0901-4aa5-b5b3-4f826b021ef7
    intent: List a worker's leave records
    question: What leave records does ADP hold for a worker?
  phrasing_ops: 1
  slug: adp-worker-leaves-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: Custom codelists applicable to the WFN APIs across worker management features
  name: ADP Worker Management Codelists API
  phrasing_intents:
  - id: c074ccbd-b37a-4e0e-afc4-cf9d54502f7d
    intent: Get worker management codes (v4)
    question: Which worker management codes are available in the v4 version?
  - id: 60f7e727-3af8-4910-89e9-c4735eef9289
    intent: Get worker management codes (v3)
    question: What worker management codes does the older v3 version return?
  phrasing_ops: 2
  slug: adp-worker-management-codelists-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: List all payroll instructions
  name: ADP Worker Payroll Instructions API
  phrasing_intents:
  - id: 16833646-8273-4837-8110-5cea3793b8ef
    intent: Get one worker payroll deduction instruction
    question: How do I look up a single deduction instruction for a worker?
  - id: c1de25c2-6bd0-4550-8f55-8fcc6acebc1f
    intent: List a worker's payroll deduction instructions
    question: What deduction instructions are set up for a worker?
  phrasing_ops: 2
  slug: adp-worker-payroll-instructions-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: APIs to manage the worker profile picture
  name: ADP Worker Profile Photo Management API
  phrasing_intents:
  - id: a1b73e92-9e2d-40f8-8a6f-3f1b5bd17c2f
    intent: Get the remove-photo event metadata
    question: What does the remove-photo event need before I can remove a worker's photo?
  - id: 60b868b8-99f7-4662-9181-33fa6ee24dd3
    intent: Remove a worker's photo
    question: How do I remove a worker's profile photo?
  - id: 1e9d32a7-32bf-4261-a3fa-bc6e75a3adde
    intent: Upload a worker profile photo
    question: How do I upload a worker's profile photo?
  - id: c05ddcc0-ba71-45dc-87d7-8b4e2a17d441
    intent: Get the upload-photo event metadata
    question: What does the upload-photo event need before I can upload a worker photo?
  phrasing_ops: 4
  slug: adp-worker-profile-photo-management-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: APIs to manage worker time card input requests
  name: ADP Worker Time Card Inputs API
  phrasing_intents:
  - id: 5dafb647-ef5e-4f3a-9504-da6ad9c0497b
    intent: Submit worker time card inputs
    question: How do I send a worker's time card data for processing?
  phrasing_ops: 1
  slug: adp-worker-time-card-inputs-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: List a worker's time off requests
  name: ADP Worker Time Off Requests API
  phrasing_intents:
  - id: f0c00538-c249-4904-9717-aa3894361d26
    intent: List a worker's time off request summaries
    question: What time off requests does a worker have pending?
  - id: 3a1428bd-7471-460f-ac47-5eb7e15e3879
    intent: Summarize team time off requests
    question: How do I see pending time off requests for my team?
  - id: 04b981a3-253d-48d3-b647-abdaa5a9bf1f
    intent: Get time off request summary metadata
    question: What metadata does the time off request summary endpoint return?
  phrasing_ops: 3
  slug: adp-worker-time-off-requests-api
- baseURL: https://api.adp.com
  baseurl_source: declared
  description: APIs to retrieve the worker data, either for a collection or a single worker
  name: ADP Workers Data Retrieval API
  phrasing_intents:
  - id: ff6cbf8f-dd8b-4d22-8086-1caa805fe384
    intent: Get worker data metadata
    question: What does the worker data retrieval API return about each worker?
  - id: 6501f53d-1c15-4ea9-902c-52a49970e0d9
    intent: Get one worker's data
    question: How do I look up a single employee's data by associate OID?
  - id: 2aa32939-9059-4187-8785-0eb593ece43b
    intent: List all workers
    question: How do I get a list of every worker I am authorized to view?
  phrasing_ops: 3
  slug: adp-workers-data-retrieval-api
artifact_total: 315
asyncapis:
- description: ''
  name: Adp Event Notifications Webhooks
  slug: adp-event-notifications-webhooks
collections:
- collection_type: open
  name: ADP Payroll Organizations API
  slug: open-adp-organizations-api
- collection_type: open
  name: ADP Payroll API
  slug: open-adp-payroll
- collection_type: open
  name: ADP Payroll Organizations PayrollInstructions API
  slug: open-adp-payrollinstructions-api
- collection_type: open
  name: ADP Payroll Organizations PayrollOutputs API
  slug: open-adp-payrolloutputs-api
- collection_type: open
  name: ADP Payroll Organizations Workers API
  slug: open-adp-workers-api
- collection_type: open
  name: ADP Workers API
  slug: open-adp-workers
common:
- group: design
  href: https://artifacts.apis.io/adp/rules/adp-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/adp-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/adp/rules/adp-rules.yml
  title: ''
  type: Spectral
  url: rules/adp-rules.yml
- group: design
  href: https://artifacts.apis.io/adp/rules/adp-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/adp-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/adp/vocabulary/adp-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/adp-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/adp/lifecycle/adp-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/adp-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/adp/a2a/adp-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/adp-a2a.yml
- group: other
  href: https://artifacts.apis.io/adp/hosts/adp-hosts.yml
  title: ''
  type: Hosts
  url: hosts/adp-hosts.yml
- group: build
  href: https://artifacts.apis.io/adp/integrations/adp-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/adp-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/adp/vendors/adp-vendors.yml
  title: ''
  type: Vendors
  url: vendors/adp-vendors.yml
- group: other
  href: https://artifacts.apis.io/adp/overlays/adp-payroll-deduction-configurations-v3-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adp-payroll-deduction-configurations-v3-overlay.yaml
- group: other
  href: https://artifacts.apis.io/adp/overlays/adp-payroll-general-ledger-documents-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adp-payroll-general-ledger-documents-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/adp/overlays/adp-payroll-pay-data-input-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adp-payroll-pay-data-input-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/adp/overlays/adp-payroll-pay-distributions-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adp-payroll-pay-distributions-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/adp/overlays/adp-payroll-pay-statements-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adp-payroll-pay-statements-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/adp/overlays/adp-payroll-payroll-group-pay-periods-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adp-payroll-payroll-group-pay-periods-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/adp/overlays/adp-payroll-payroll-outputs-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adp-payroll-payroll-outputs-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/adp/overlays/adp-payroll-tax-policy-eligibility-solutions-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adp-payroll-tax-policy-eligibility-solutions-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/adp/overlays/adp-payroll-us-tax-profiles-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adp-payroll-us-tax-profiles-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/adp/overlays/adp-payroll-us-tax-profiles-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adp-payroll-us-tax-profiles-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/adp/overlays/adp-payroll-worker-payroll-instructions-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adp-payroll-worker-payroll-instructions-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/adp/overlays/adp-hr-corporate-directory-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adp-hr-corporate-directory-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/adp/overlays/adp-hr-hr-work-assignment-management-v3-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adp-hr-hr-work-assignment-management-v3-overlay.yaml
- group: other
  href: https://artifacts.apis.io/adp/overlays/adp-hr-hr-worker-profiles-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adp-hr-hr-worker-profiles-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/adp/overlays/adp-hr-personal-contacts-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adp-hr-personal-contacts-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/adp/overlays/adp-hr-worker-associate-profiles-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adp-hr-worker-associate-profiles-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/adp/overlays/adp-hr-worker-demographics-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adp-hr-worker-demographics-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/adp/overlays/adp-hr-worker-leaves-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adp-hr-worker-leaves-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/adp/overlays/adp-hr-workers-biological-data-management-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adp-hr-workers-biological-data-management-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/adp/overlays/adp-hr-workers-business-communication-management-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adp-hr-workers-business-communication-management-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/adp/overlays/adp-hr-workers-compensation-management-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adp-hr-workers-compensation-management-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/adp/overlays/adp-hr-workers-custom-data-management-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adp-hr-workers-custom-data-management-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/adp/overlays/adp-hr-workers-data-integration-management-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adp-hr-workers-data-integration-management-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/adp/overlays/adp-hr-workers-demographic-data-management-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adp-hr-workers-demographic-data-management-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/adp/overlays/adp-hr-workers-identification-management-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adp-hr-workers-identification-management-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/adp/overlays/adp-hr-workers-ksaoc-management-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adp-hr-workers-ksaoc-management-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/adp/overlays/adp-hr-workers-lifecycle-management-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adp-hr-workers-lifecycle-management-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/adp/overlays/adp-hr-workers-person-custom-data-management-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adp-hr-workers-person-custom-data-management-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/adp/overlays/adp-hr-workers-personal-communication-management-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adp-hr-workers-personal-communication-management-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/adp/overlays/adp-hr-workers-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adp-hr-workers-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/adp/overlays/adp-hr-workers-work-assignment-management-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adp-hr-workers-work-assignment-management-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/adp/overlays/adp-hr-workers-work-deployment-management-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adp-hr-workers-work-deployment-management-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/adp/overlays/adp-time-data-collection-entries-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adp-time-data-collection-entries-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/adp/overlays/adp-time-labor-allocation-code-uploads-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adp-time-labor-allocation-code-uploads-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/adp/overlays/adp-time-team-time-cards-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adp-time-team-time-cards-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/adp/overlays/adp-time-time-card-inputs-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adp-time-time-card-inputs-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/adp/overlays/adp-time-time-cards-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adp-time-time-cards-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/adp/overlays/adp-time-time-off-balances-v3-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adp-time-time-off-balances-v3-overlay.yaml
- group: other
  href: https://artifacts.apis.io/adp/overlays/adp-time-time-off-requests-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adp-time-time-off-requests-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/adp/overlays/adp-time-time-off-requests-v3-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adp-time-time-off-requests-v3-overlay.yaml
- group: other
  href: https://artifacts.apis.io/adp/overlays/adp-time-work-schedule-entry-uploads-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adp-time-work-schedule-entry-uploads-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/adp/overlays/adp-time-work-schedules-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adp-time-work-schedules-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/adp/overlays/adp-benefits-beneficiaries-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adp-benefits-beneficiaries-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/adp/overlays/adp-benefits-dependents-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adp-benefits-dependents-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/adp/overlays/adp-benefits-external-plans-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adp-benefits-external-plans-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/adp/overlays/adp-talent-associate-certifications-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adp-talent-associate-certifications-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/adp/overlays/adp-talent-associate-competencies-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adp-talent-associate-competencies-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/adp/overlays/adp-talent-associate-educational-degrees-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adp-talent-associate-educational-degrees-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/adp/overlays/adp-talent-associate-languages-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adp-talent-associate-languages-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/adp/overlays/adp-talent-associate-licenses-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adp-talent-associate-licenses-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/adp/overlays/adp-talent-associate-memberships-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adp-talent-associate-memberships-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/adp/overlays/adp-talent-associate-recognitions-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adp-talent-associate-recognitions-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/adp/overlays/adp-staffing-job-applicants-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adp-staffing-job-applicants-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/adp/overlays/adp-staffing-job-applications-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adp-staffing-job-applications-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/adp/overlays/adp-staffing-job-requisitions-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adp-staffing-job-requisitions-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/adp/overlays/adp-staffing-recruiting-questionnaires-v3-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adp-staffing-recruiting-questionnaires-v3-overlay.yaml
- group: other
  href: https://artifacts.apis.io/adp/overlays/adp-hcm-applicant-onboarding-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adp-hcm-applicant-onboarding-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/adp/overlays/adp-hcm-validation-tables-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adp-hcm-validation-tables-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/adp/overlays/adp-hcm-wfn-codelists-v3-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adp-hcm-wfn-codelists-v3-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/adp/plans/adp-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/adp-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/adp/rate-limits/adp-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/adp-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/adp/finops/adp-finops.yml
  title: ''
  type: FinOps
  url: finops/adp-finops.yml
- group: start
  title: ''
  type: SignUp
  url: https://developers.adp.com/getting-started/partner-integration-overview
- group: docs
  title: ''
  type: APIReference
  url: https://developers.adp.com/apis/api-explorer
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.adp.com
- group: start
  title: ''
  type: Quickstart
  url: https://developers.adp.com/getting-started/client-integration-overview
- group: commercial
  title: ''
  type: Pricing
  url: https://www.adp.com/what-we-offer/integrations/api-central.aspx
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.adp.com/legal.aspx
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.adp.com/privacy.aspx
- group: build
  href: https://artifacts.apis.io/adp/postman/adp-wfn-postman-collection.json
  title: ''
  type: Postman
  url: postman/adp-wfn-postman-collection.json
- group: design
  href: https://artifacts.apis.io/adp/conventions/adp-conventions.yml
  title: ''
  type: Conventions
  url: conventions/adp-conventions.yml
- group: design
  href: https://artifacts.apis.io/adp/errors/adp-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/adp-problem-types.yml
- group: design
  href: https://artifacts.apis.io/adp/conformance/adp-conformance.yml
  title: ''
  type: Conformance
  url: conformance/adp-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.adp.com/about-adp/data-security.aspx
- group: auth
  href: https://artifacts.apis.io/adp/security/adp-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/adp-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/adp/security/adp-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/adp-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.adp.com/about-adp/data-security/vulnerability-disclosure.aspx
- group: design
  href: https://artifacts.apis.io/adp/lifecycle/adp-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/adp-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/adp/changelog/adp-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/adp-changelog.yml
- group: design
  href: https://artifacts.apis.io/adp/data-model/adp-data-model.yml
  title: ''
  type: DataModel
  url: data-model/adp-data-model.yml
- group: build
  href: https://artifacts.apis.io/adp/packages/adp-packages.yml
  title: ''
  type: Packages
  url: packages/adp-packages.yml
- group: build
  href: https://artifacts.apis.io/adp/packages/adp-packages.yml
  title: ''
  type: SDKs
  url: packages/adp-packages.yml
- group: design
  href: https://artifacts.apis.io/adp/components/adp-components.yml
  title: ''
  type: Components
  url: components/adp-components.yml
- group: start
  href: https://artifacts.apis.io/adp/sandbox/adp-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/adp-sandbox.yml
- group: design
  href: https://artifacts.apis.io/adp/asyncapi/adp-event-notifications-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/adp-event-notifications-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/adp/mcp/adp-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/adp-mcp.yml
- group: agent
  href: https://artifacts.apis.io/adp/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/adp/well-known/adp-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/adp-well-known.yml
- group: agent
  href: https://artifacts.apis.io/adp/llms/adp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adp-llms.txt
- group: start
  title: ''
  type: Signup
  url: https://developers.adp.com/articles/guide/registration
- group: other
  title: ''
  type: Marketplace
  url: https://apps.adp.com
- group: operate
  title: ''
  type: Support
  url: https://developers.adp.com/articles/guide/support
- group: company
  title: ''
  type: Website
  url: https://www.adp.com/
- group: other
  href: https://artifacts.apis.io/adp/capabilities/adp-capability-edges.yml
  title: ADP Business Capability Map
  type: CapabilityMap
  url: capabilities/adp-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/adp/agentic-access/adp-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/adp-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/adp/security/adp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adp-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/adp/authentication/adp-authentication.yml
  title: ''
  type: Authentication
  url: authentication/adp-authentication.yml
- group: auth
  href: https://artifacts.apis.io/adp/scopes/adp-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/adp-scopes.yml
- group: company
  title: ''
  type: Blog
  url: https://www.adp.com/~/spark_feed/insights-trends
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/adpllc
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/adp
- group: start
  title: ''
  type: Portal
  url: https://developers.adp.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.adp.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.adp.com/getting-started/client-integration-overview
- group: auth
  title: ''
  type: Authentication
  url: https://developers.adp.com/getting-started/client-integration-overview
- group: docs
  href: https://artifacts.apis.io/adp/openapi/_original/adp-workers-openapi.yml
  title: ADP Workers OpenAPI
  type: OpenAPI
  url: openapi/_original/adp-workers-openapi.yml
- group: docs
  href: https://artifacts.apis.io/adp/openapi/_original/adp-payroll-openapi.yml
  title: ADP Payroll OpenAPI
  type: OpenAPI
  url: openapi/_original/adp-payroll-openapi.yml
- group: docs
  href: https://artifacts.apis.io/adp/json-schema/adp-worker-schema.json
  title: ADP Worker JSON Schema
  type: JSONSchema
  url: json-schema/adp-worker-schema.json
- group: design
  href: https://artifacts.apis.io/adp/json-ld/adp-context.jsonld
  title: ADP JSON-LD Context
  type: JSONLD
  url: json-ld/adp-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/adp/terms/adp-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/adp-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/adp/privacy/adp-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/adp-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/adp/compliance/adp-compliance.yml
  title: ''
  type: Attestations
  url: compliance/adp-compliance.yml
- group: other
  href: https://artifacts.apis.io/adp/eligibility/adp-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/adp-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/adp/ai-preferences/adp-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/adp-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/adp/data-license/adp-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/adp-data-license.yml
- group: company
  title: ''
  type: Website
  url: https://www.adp.com/what-we-offer/products/adp-workforce-now.aspx
coverage:
  checked: '2026-12-07'
  detail: API discovery endpoints return 401, indicating authentication is required for OpenAPI and GraphQL.
  evidence:
  - status: 401
    url: https://api.adp.com/openapi.json
  - status: 401
    url: https://api.adp.com/graphql
  reason: auth-required
  state: gated
created: '2026-03-18'
description: ADP provides payroll, tax, human resources and workforce management solutions. It offers small‑business payroll and HR tools for 1‑49 employees, midsized payroll and HR platforms for 50‑1,000+ employees, and enterprise HCM suites for large organizations. Its services include payroll processing, benefits administration, time and attendance, compliance, and PEO outsourcing.
examples:
- key_count: 2
  name: ADP Payroll Amount Value Example
  slug: adp-payroll-amount-value-example
- key_count: 2
  name: ADP Payroll Deduction Item Example
  slug: adp-payroll-deduction-item-example
- key_count: 3
  name: ADP Payroll Earning Item Example
  slug: adp-payroll-earning-item-example
- key_count: 1
  name: ADP Payroll Error Message Example
  slug: adp-payroll-error-message-example
- key_count: 4
  name: ADP Payroll Payroll Instruction Example
  slug: adp-payroll-payroll-instruction-example
- key_count: 4
  name: ADP Payroll Payroll Instruction Request Example
  slug: adp-payroll-payroll-instruction-request-example
- key_count: 3
  name: ADP Payroll Payroll Output Example
  slug: adp-payroll-payroll-output-example
- key_count: 1
  name: ADP Payroll Payroll Output Response Example
  slug: adp-payroll-payroll-output-response-example
- key_count: 4
  name: ADP Payroll Payroll Output Summary Example
  slug: adp-payroll-payroll-output-summary-example
- key_count: 2
  name: ADP Payroll Payroll Outputs Response Example
  slug: adp-payroll-payroll-outputs-response-example
- key_count: 3
  name: ADP Payroll Tax Item Example
  slug: adp-payroll-tax-item-example
- key_count: 1
  name: ADP Payroll Worker Outputs Response Example
  slug: adp-payroll-worker-outputs-response-example
- key_count: 9
  name: ADP Payroll Worker Pay Output Example
  slug: adp-payroll-worker-pay-output-example
- key_count: 6
  name: ADP Workers Address Example
  slug: adp-workers-address-example
- key_count: 2
  name: ADP Workers Confirm Message Example
  slug: adp-workers-confirm-message-example
- key_count: 3
  name: ADP Workers Department Example
  slug: adp-workers-department-example
- key_count: 1
  name: ADP Workers Event Response Example
  slug: adp-workers-event-response-example
- key_count: 5
  name: ADP Workers Person Example
  slug: adp-workers-person-example
- key_count: 10
  name: ADP Workers Work Assignment Example
  slug: adp-workers-work-assignment-example
- key_count: 5
  name: ADP Workers Worker Example
  slug: adp-workers-worker-example
- key_count: 1
  name: ADP Workers Worker Hire Event Example
  slug: adp-workers-worker-hire-event-example
- key_count: 1
  name: ADP Workers Worker Response Example
  slug: adp-workers-worker-response-example
- key_count: 1
  name: ADP Workers Worker Terminate Event Example
  slug: adp-workers-worker-terminate-event-example
- key_count: 2
  name: ADP Workers Workers Response Example
  slug: adp-workers-workers-response-example
features:
- description: Manage the complete worker lifecycle including hiring, onboarding, job changes, and termination through REST APIs.
  name: Worker Lifecycle Management
- description: Programmatic access to payroll runs, payroll output data, and compensation analysis across ADP platforms.
  name: Payroll Processing
- description: Embed ADP payroll capabilities directly into ISV and partner applications with white-label support.
  name: Embedded Payroll
- description: Manage employee benefits enrollment, eligibility, and plan data with carrier connectivity support.
  name: Benefits Administration
- description: Access department structures, organizational hierarchies, and work assignment data.
  name: Organizational Data
- description: Retrieve payroll and workforce data in CSV-formatted bulk exports for analytics and reporting.
  name: Bulk Data Export
finops:
- has_sources: true
  method: derived
  name: ADP Finops
  primary_unit: ''
  service_category: ''
  slug: adp-finops
  template: true
integrations:
- description: Full integration with ADP Workforce Now for mid-market HR, payroll, talent, and benefits management.
  name: ADP Workforce Now
- description: Enterprise-grade HCM integration for large organizations with complex payroll and HR requirements.
  name: ADP Vantage HCM
- description: Payroll and HR integration for small businesses using the ADP RUN platform.
  name: ADP RUN Powered by ADP
json_schemas:
- name: AmountValue
  property_count: 2
  slug: adp-payroll-amount-value
- name: DeductionItem
  property_count: 2
  slug: adp-payroll-deduction-item
- name: EarningItem
  property_count: 3
  slug: adp-payroll-earning-item
- name: ErrorMessage
  property_count: 1
  slug: adp-payroll-error-message
- name: PayrollOutputResponse
  property_count: 1
  slug: adp-payroll-output-response
- name: PayrollOutputsResponse
  property_count: 2
  slug: adp-payroll-outputs-response
- name: PayrollInstructionRequest
  property_count: 4
  slug: adp-payroll-payroll-instruction-request
- name: PayrollInstruction
  property_count: 4
  slug: adp-payroll-payroll-instruction
- name: PayrollOutputResponse
  property_count: 1
  slug: adp-payroll-payroll-output-response
- name: PayrollOutput
  property_count: 3
  slug: adp-payroll-payroll-output
- name: PayrollOutputSummary
  property_count: 4
  slug: adp-payroll-payroll-output-summary
- name: PayrollOutputsResponse
  property_count: 2
  slug: adp-payroll-payroll-outputs-response
- name: TaxItem
  property_count: 3
  slug: adp-payroll-tax-item
- name: WorkerOutputsResponse
  property_count: 1
  slug: adp-payroll-worker-outputs-response
- name: WorkerPayOutput
  property_count: 9
  slug: adp-payroll-worker-pay-output
- name: WorkerOutputsResponse
  property_count: 1
  slug: adp-worker-outputs-response
- name: ADP Worker
  property_count: 6
  slug: adp-worker
- name: Address
  property_count: 6
  slug: adp-workers-address
- name: ConfirmMessage
  property_count: 2
  slug: adp-workers-confirm-message
- name: Department
  property_count: 3
  slug: adp-workers-department
- name: EventResponse
  property_count: 1
  slug: adp-workers-event-response
- name: Person
  property_count: 5
  slug: adp-workers-person
- name: WorkAssignment
  property_count: 10
  slug: adp-workers-work-assignment
- name: WorkerHireEvent
  property_count: 1
  slug: adp-workers-worker-hire-event
- name: WorkerResponse
  property_count: 1
  slug: adp-workers-worker-response
- name: Worker
  property_count: 5
  slug: adp-workers-worker
- name: WorkerTerminateEvent
  property_count: 1
  slug: adp-workers-worker-terminate-event
- name: WorkersResponse
  property_count: 2
  slug: adp-workers-workers-response
json_structures:
- name: ADP Payroll Amount Value Structure
  property_count: 2
  slug: adp-payroll-amount-value-structure
- name: ADP Payroll Deduction Item Structure
  property_count: 2
  slug: adp-payroll-deduction-item-structure
- name: ADP Payroll Earning Item Structure
  property_count: 3
  slug: adp-payroll-earning-item-structure
- name: ADP Payroll Error Message Structure
  property_count: 1
  slug: adp-payroll-error-message-structure
- name: ADP Payroll Payroll Instruction Request Structure
  property_count: 4
  slug: adp-payroll-payroll-instruction-request-structure
- name: ADP Payroll Payroll Instruction Structure
  property_count: 4
  slug: adp-payroll-payroll-instruction-structure
- name: ADP Payroll Payroll Output Response Structure
  property_count: 1
  slug: adp-payroll-payroll-output-response-structure
- name: ADP Payroll Payroll Output Structure
  property_count: 3
  slug: adp-payroll-payroll-output-structure
- name: ADP Payroll Payroll Output Summary Structure
  property_count: 4
  slug: adp-payroll-payroll-output-summary-structure
- name: ADP Payroll Payroll Outputs Response Structure
  property_count: 2
  slug: adp-payroll-payroll-outputs-response-structure
- name: ADP Payroll Tax Item Structure
  property_count: 3
  slug: adp-payroll-tax-item-structure
- name: ADP Payroll Worker Outputs Response Structure
  property_count: 1
  slug: adp-payroll-worker-outputs-response-structure
- name: ADP Payroll Worker Pay Output Structure
  property_count: 9
  slug: adp-payroll-worker-pay-output-structure
- name: ADP Workers Address Structure
  property_count: 6
  slug: adp-workers-address-structure
- name: ADP Workers Confirm Message Structure
  property_count: 2
  slug: adp-workers-confirm-message-structure
- name: ADP Workers Department Structure
  property_count: 3
  slug: adp-workers-department-structure
- name: ADP Workers Event Response Structure
  property_count: 1
  slug: adp-workers-event-response-structure
- name: ADP Workers Person Structure
  property_count: 5
  slug: adp-workers-person-structure
- name: ADP Workers Work Assignment Structure
  property_count: 10
  slug: adp-workers-work-assignment-structure
- name: ADP Workers Worker Hire Event Structure
  property_count: 1
  slug: adp-workers-worker-hire-event-structure
- name: ADP Workers Worker Response Structure
  property_count: 1
  slug: adp-workers-worker-response-structure
- name: ADP Workers Worker Structure
  property_count: 5
  slug: adp-workers-worker-structure
- name: ADP Workers Worker Terminate Event Structure
  property_count: 1
  slug: adp-workers-worker-terminate-event-structure
- name: ADP Workers Workers Response Structure
  property_count: 2
  slug: adp-workers-workers-response-structure
jsonld:
- class_count: 0
  name: Adp Context
  property_count: 5
  slug: adp-context
- class_count: 0
  name: Adp Payroll Context
  property_count: 0
  slug: adp-payroll-context
- class_count: 0
  name: Adp Workers Context
  property_count: 0
  slug: adp-workers-context
layout: provider
mcp_servers:
- description: MCP server; 245 tools listed. A candidate, not confirmed as published by the provider.
  name: ADP MCP Server
  slug: adp-mcp-yml
modified: '2026-05-19'
name: ADP
nav: Providers
network: true
overview: 'ADP publishes 61 API contracts, indexed on the [APIs.io](https://apis.io/) network as 197 APIs, including Organizations API, PayrollInstructions API, Workers API, and 194 more. Tagged areas include Benefits, HCM, Human Resources, Payroll, and Workforce.


  The ADP catalog on APIs.io includes 1 event-driven AsyncAPI specification, 3 JSON-LD contexts, and 3 Spectral governance rulesets.


  ADP''s developer surface includes signup flow, API reference, quickstart, pricing, changelog, sandbox, support, and 118 more developer resources.'
plans:
- name: ADP Plans Pricing
  plan_count: 0
  slug: adp-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 1
  name: ADP Rate Limits
  slug: adp-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: ADP — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: adp-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 115
  extends:
  - spectral:oas
  name: ADP API Rules
  rule_count: 74
  severity_counts:
    error: 49
    hint: 0
    info: 2
    warn: 23
  slug: adp-rules
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: ADP API Rules
  rule_count: 15
  severity_counts:
    error: 8
    hint: 0
    info: 2
    warn: 5
  slug: adp-spectral-rules
scopes:
- name: ADP Scopes
  scope_count: 3
  slug: adp-scopes
  summary_line: 3 scopes · clientCredentials
score:
  band: developing
  composite: 48.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.01
      facet: regulatory
      mean: 18.8
      score: 52.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.63
  coverage:
    artifact_dirs: 54
    catalog_earned: 59.4
    catalog_earned_first_party: 0.0
    catalog_gap: 55.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 45.5
    contract_quality: 28.4
    developer_ergonomics: 33.0
    discoverability: 75.0
    operational_transparency: 47.6
  previous_composite: 48.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 190
      marker_coverage: 98.4
      total: 193
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: sox
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 52.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/adp/adp-2026-06-20T165046.png
security:
- kind: authentication
  name: ADP Authentication
  slug: adp-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: ADP Domain Security
  slug: adp-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ADP Vulnerability Disclosure
  slug: adp-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: ADP Trust Center
  slug: adp-trust-center
  summary_line: SOC 1 Type 2, SOC 2 Type 2, ISO/IEC 27001, ISO/IEC 27701, PCI DSS, Sarbanes-Oxley (SOX)
skill_count: 6
skills:
- name: adp-change-a-worker-email
  slug: adp-change-a-worker-email
  url: https://artifacts.apis.io/adp/skills/adp-change-a-worker-email.md
- name: adp-consume-event-notifications
  slug: adp-consume-event-notifications
  url: https://artifacts.apis.io/adp/skills/adp-consume-event-notifications.md
- name: adp-pay-data-and-statements
  slug: adp-pay-data-and-statements
  url: https://artifacts.apis.io/adp/skills/adp-pay-data-and-statements.md
- name: adp-read-the-workforce
  slug: adp-read-the-workforce
  url: https://artifacts.apis.io/adp/skills/adp-read-the-workforce.md
- name: adp-terminate-and-rehire
  slug: adp-terminate-and-rehire
  url: https://artifacts.apis.io/adp/skills/adp-terminate-and-rehire.md
- name: adp-time-off-request
  slug: adp-time-off-request
  url: https://artifacts.apis.io/adp/skills/adp-time-off-request.md
slug: adp
tags:
- Benefits
- HCM
- Human Resources
- Payroll
- Workforce
- Employee Benefits
- Workforce Management
- Time and Attendance
- Talent Management
use_cases:
- description: Synchronize worker data between ADP and third-party HRIS, ERP, and workforce management systems.
  name: HCM Integration
- description: Automate payroll instruction submission and output retrieval for streamlined payroll processing workflows.
  name: Payroll Automation
- description: Extract headcount, compensation, and departmental data for workforce planning and business intelligence.
  name: Workforce Analytics
- description: Integrate ADP payroll processing directly into partner software applications for small business customers.
  name: ISV Embedded Payroll
website: https://www.adp.com/
---
