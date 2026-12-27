---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 73
  human_in_the_loop: 0
  name: Kota Agentic Access
  operation_count: 172
  slug: kota-agentic-access
  summary_line: 172 operations · 73 acting
api_count: 2
apis:
- baseURL: https://api.kota.io
  baseurl_source: declared
  description: The Associated Persons API from Kota — 2 operation(s) for associated persons.
  name: Kota Associated Persons API
  phrasing_intents:
  - id: CreateAssociatedPerson
    intent: Add a dependent or beneficiary to an employee
    question: How do I add a dependent or beneficiary to an employee?
  - id: ListAssociatedPersons
    intent: List an employee's dependents and beneficiaries
    question: Which dependents and beneficiaries are linked to an employee?
  - id: RetrieveAssociatedPerson
    intent: Get one associated person
    question: What details are stored for a single dependent or beneficiary?
  - id: UpdateAssociatedPerson
    intent: Update an associated person
    question: Can I change a dependent's phone number or email?
  - id: DeleteAssociatedPerson
    intent: Delete an associated person
    question: Can a dependent or beneficiary be permanently removed?
  phrasing_ops: 5
  slug: kota-associated-persons-api
- baseURL: https://api.kota.io
  baseurl_source: declared
  description: The Contribution Reports API from Kota — 5 operation(s) for contribution reports.
  name: Kota Contribution Reports API
  phrasing_intents:
  - id: RetrieveContributionReport
    intent: Get a contribution report
    question: How do I view the details of one contribution report?
  - id: ListContributionReports
    intent: List contribution reports
    question: Which contribution reports exist for an employer?
  - id: FinalizeContributionReport
    intent: Finalize a contribution report
    question: How do I lock a contribution report so it can't be changed?
  - id: RetrieveEmployeeBreakdownForContributionReport
    intent: Get one employee's contribution breakdown
    question: How much did a single employee contribute in a report?
  - id: ListEmployeeBreakdownsForContributionReport
    intent: List employee breakdowns in a report
    question: Who are the employees in a contribution report and how much did each contribute?
  phrasing_ops: 5
  slug: kota-contribution-reports-api
- baseURL: https://api.kota.io
  baseurl_source: declared
  description: The Dependents Management Intents API from Kota — 6 operation(s) for dependents management intents.
  name: Kota Dependents Management Intents API
  phrasing_intents:
  - id: RetrieveDependentsManagementIntent
    intent: Get a dependents management intent
    question: What dependents are on a dependents management intent?
  - id: GetAssociatedPersonsEligibility
    intent: Check dependents' eligibility on an intent
    question: Which dependents on an intent are eligible for coverage?
  - id: AddDependentsToDependentsManagementIntent
    intent: Add dependents to an intent
    question: How do I add a dependent to a dependents management intent?
  - id: RemoveDependentFromDependentsManagementIntent
    intent: Remove a dependent from an intent
    question: How do I take a dependent off a dependents management intent?
  - id: ConfirmDependentsManagementIntent
    intent: Confirm a dependents management intent
    question: How do I submit the final list of dependents for processing?
  - id: CancelDependentsManagementIntent
    intent: Cancel a dependents management intent
    question: How do I cancel a dependents management intent?
  phrasing_ops: 6
  slug: kota-dependents-management-intents-api
- baseURL: https://api.kota.io
  baseurl_source: declared
  description: The Embed Sessions API from Kota — 1 operation(s) for embed sessions.
  name: Kota Embed Sessions API
  phrasing_intents:
  - id: CreateEmbedSession
    intent: Get an embedded SDK token
    question: How do I get an embedded SDK token for an employer or employee?
  phrasing_ops: 1
  slug: kota-embed-sessions-api
- baseURL: https://api.kota.io
  baseurl_source: declared
  description: The employees API from Kota — 4 operation(s) for employees.
  name: Kota Employees API
  phrasing_intents:
  - id: list-employees
    intent: List employees
    question: Which employees are onboarding or offboarding right now?
  - id: create-employee
    intent: Add an employee
    question: How do I add a new employee to an employer?
  - id: retrieve-employee
    intent: Get an employee
    question: What are the details of a specific employee?
  - id: update-employee
    intent: Update an employee
    question: How do I change an employee's phone number or email?
  - id: offboard-employee
    intent: Offboard an employee
    question: How do I schedule an employee for offboarding?
  - id: cancel-offboarding-employee
    intent: Cancel an employee's offboarding
    question: How do I stop an employee from being offboarded?
  phrasing_ops: 6
  slug: kota-employees-api
- baseURL: https://api.kota.io
  baseurl_source: declared
  description: The employers API from Kota — 3 operation(s) for employers.
  name: Kota Employers API
  phrasing_intents:
  - id: list-employers
    intent: List employers
    question: Which employers have we onboarded?
  - id: create-employer
    intent: Create an employer
    question: How do I add a new company as an employer?
  - id: retrieve-employer
    intent: Get an employer
    question: What are the details of a specific employer?
  - id: update-employer
    intent: Update an employer
    question: Can I change an employer's address or contact details?
  - id: offboard-employer
    intent: Offboard an employer
    question: How do I terminate an employer's scheme and offboard their employees?
  phrasing_ops: 5
  slug: kota-employers-api
- baseURL: https://api.kota.io
  baseurl_source: declared
  description: The Enrolment Intents API from Kota — 7 operation(s) for enrolment intents.
  name: Kota Enrolment Intents API
  phrasing_intents:
  - id: CreateEnrolmentIntent
    intent: Enrol an employee into a group
    question: How do I enrol an employee into a group?
  - id: ListEnrolmentIntents
    intent: List enrolment intents
    question: Which enrolment intents exist for an employee?
  - id: UpdateEnrolmentIntentConfiguration
    intent: Change policy configuration of an enrolment intent
    question: Can I change the policy start date on an enrolment intent?
  - id: RetrieveEnrolmentIntent
    intent: Get an enrolment intent
    question: What is the status of an enrolment intent?
  - id: ListEnrolmentIntentRequirements
    intent: List requirements for an enrolment intent
    question: What still needs to be done before an enrolment intent can proceed?
  - id: ConfirmEnrolmentIntent
    intent: Confirm an enrolment intent
    question: How do I confirm an enrolment intent that is pending confirmation?
  - id: RejectEnrolmentIntent
    intent: Reject an enrolment intent
    question: Can I reject an enrolment intent that is still pending?
  - id: SubmitEnrolmentIntentCoverageSelections
    intent: Submit coverage selections for an enrolment intent
    question: How do I pick plan coverage options for an enrolment intent?
  phrasing_ops: 9
  slug: kota-enrolment-intents-api
- baseURL: https://api.kota.io
  baseurl_source: declared
  description: The events API from Kota — 3 operation(s) for events.
  name: Kota Events API
  phrasing_intents:
  - id: list-events
    intent: List events
    question: What events have happened in the last 30 days?
  - id: retrieve-event
    intent: Get an event
    question: How do I look up one event by its ID?
  - id: replay-event
    intent: Replay an event to all endpoints
    question: How do I resend an event to every subscription endpoint that matches it?
  phrasing_ops: 3
  slug: kota-events-api
- baseURL: https://api.kota.io
  baseurl_source: declared
  description: The Group Policies API from Kota — 2 operation(s) for group policies.
  name: Kota Group Policies API
  phrasing_intents:
  - id: ListGroupPolicies
    intent: List group policies
    question: Which group policies are active or scheduled for a group?
  - id: RetrieveGroupPolicy
    intent: Get a group policy
    question: How do I look up one group policy by ID?
  phrasing_ops: 2
  slug: kota-group-policies-api
- baseURL: https://api.kota.io
  baseurl_source: declared
  description: The Group Policy Intents API from Kota — 3 operation(s) for group policy intents.
  name: Kota Group Policy Intents API
  phrasing_intents:
  - id: CreateGroupPolicyIntent
    intent: Start policy setup from a quote intent
    question: How do I turn a group quote intent into a policy intent?
  - id: ListGroupPolicyIntents
    intent: List group policy intents
    question: Which group policy intents exist for a plan or group?
  - id: RetrieveGroupPolicyIntent
    intent: Get a group policy intent
    question: What are the details of a group policy intent?
  - id: ListGroupPolicyIntentRequirements
    intent: List requirements for a policy intent
    question: What documents or details are still missing for a policy intent?
  phrasing_ops: 4
  slug: kota-group-policy-intents-api
- baseURL: https://api.kota.io
  baseurl_source: declared
  description: The Group Quote Intents API from Kota — 5 operation(s) for group quote intents.
  name: Kota Group Quote Intents API
  phrasing_intents:
  - id: CreateGroupQuoteIntent
    intent: Request a group quote
    question: How do I request a quote for a group and plan?
  - id: ListGroupQuoteIntents
    intent: List group quote intents
    question: Which group quote intents exist for a group?
  - id: RetrieveGroupQuoteIntent
    intent: Get a group quote intent
    question: What is the status of a group quote intent?
  - id: ListGroupQuoteIntentRequirements
    intent: List requirements for a group quote
    question: What do I need to provide before a group quote can be generated?
  - id: GetGroupQuoteIntentQuote
    intent: Get the quote for a group quote intent
    question: Where do I get the pricing and PDF for a group quote?
  - id: RejectGroupQuoteIntent
    intent: Reject a group quote intent
    question: How do I decline a group quote when the employer doesn't proceed?
  phrasing_ops: 6
  slug: kota-group-quote-intents-api
- baseURL: https://api.kota.io
  baseurl_source: declared
  description: The groups API from Kota — 4 operation(s) for groups.
  name: Kota Groups API
  phrasing_intents:
  - id: list-groups
    intent: List groups
    question: Which groups have been set up for my employer?
  - id: create-group
    intent: Create a group
    question: How do I create a new group for an employer?
  - id: retrieve-group
    intent: Get a group
    question: What name and description does a particular group have?
  - id: update-group
    intent: Rename or redescribe a group
    question: Can I rename an existing group?
  - id: list-group-employees
    intent: List employees in a group
    question: Who is enrolled in a given group?
  - id: add-employee-to-group
    intent: Add an employee to a group
    question: How do I add an existing employee to a group?
  - id: check-group-eligibility
    intent: Check an employee's eligibility for a group
    question: Does a given employee qualify for a group without being added?
  phrasing_ops: 7
  slug: kota-groups-api
- baseURL: https://api.kota.io
  baseurl_source: declared
  description: The Health Insurance API from Kota — 8 operation(s) for health insurance.
  name: Kota Health Insurance API
  phrasing_intents:
  - id: RetrieveEmployerHealthInsuranceQuote
    intent: Get one employer health insurance quote
    question: Can I look up a single group health insurance quote for my employer?
  - id: ListEmployerHealthInsuranceQuotes
    intent: List employer health insurance quotes
    question: Which group health insurance quotes have I received as an employer?
  - id: RetrieveEmployerHealthInsurancePolicy
    intent: Get an employer health insurance policy
    question: Can I fetch one group health insurance policy for my employer?
  - id: ListEmployerHealthInsurancePolicies
    intent: List employer health insurance policies
    question: Which group health insurance policies does my employer hold?
  - id: RetrieveEmployeeHealthInsuranceOffer
    intent: Get an employee health insurance offer
    question: Can I look up one group health insurance offer made to an employee?
  - id: ListEmployeeHealthInsuranceOffers
    intent: List employee health insurance offers
    question: Which group health insurance offers have been made to an employee?
  - id: ListEmployeeHealthInsurancePolicies
    intent: List an employee's health insurance policies
    question: Which group health insurance policies does an employee have?
  - id: RetrieveEmployeeHealthInsurancePolicy
    intent: Get an employee health insurance policy
    question: Can I fetch one group health insurance policy an employee holds?
  phrasing_ops: 8
  slug: kota-health-insurance-api
- baseURL: https://api.kota.io
  baseurl_source: declared
  description: The Hosted Sessions API from Kota — 1 operation(s) for hosted sessions.
  name: Kota Hosted Sessions API
  phrasing_intents:
  - id: CreateHostedSession
    intent: Get a one-off link to authenticate an employee
    question: How do I get a link so an employee can authenticate with the hosted session?
  phrasing_ops: 1
  slug: kota-hosted-sessions-api
- baseURL: https://api.kota.io
  baseurl_source: declared
  description: The plans API from Kota — 2 operation(s) for plans.
  name: Kota Plans API
  phrasing_intents:
  - id: list-plans
    intent: List health insurance plans
    question: Which health insurance plans are available in a given country?
  - id: retrieve-plan
    intent: Get a health insurance plan
    question: What does a specific health insurance plan cover?
  phrasing_ops: 2
  slug: kota-plans-api
- baseURL: https://api.kota.io
  baseurl_source: declared
  description: The policies API from Kota — 2 operation(s) for policies.
  name: Kota Policies API
  phrasing_intents:
  - id: list-policies
    intent: List employee insurance policies
    question: Which insurance policies are active or scheduled for an employee?
  - id: retrieve-policy
    intent: Get one insurance policy
    question: What are the details of a specific policy?
  phrasing_ops: 2
  slug: kota-policies-api
- baseURL: https://api.kota.io
  baseurl_source: declared
  description: The Policy Amendment Intents API from Kota — 5 operation(s) for policy amendment intents.
  name: Kota Policy Amendment Intents API
  phrasing_intents:
  - id: ListPolicyAmendmentIntents
    intent: List a policy's amendment intents
    question: What amendment intents exist for a policy?
  - id: CreatePolicyAmendmentIntent
    intent: Start a policy amendment
    question: How do I add or remove dependents from a policy?
  - id: RetrievePolicyAmendmentIntent
    intent: Get a policy amendment intent
    question: What changes are included in a specific amendment intent?
  - id: ConfirmPolicyAmendmentIntent
    intent: Confirm a policy amendment
    question: How do I accept the quote and confirm a policy amendment?
  - id: CancelPolicyAmendmentIntent
    intent: Cancel a policy amendment
    question: How do I cancel a policy amendment I no longer want?
  - id: CreateDependentsManagementIntentForPolicyAmendment
    intent: Manage dependents as an amendment sub-intent
    question: How do I add or remove dependents as part of a policy amendment?
  phrasing_ops: 6
  slug: kota-policy-amendment-intents-api
- baseURL: https://api.kota.io
  baseurl_source: declared
  description: The Policy Import Intents API from Kota — 2 operation(s) for policy import intents.
  name: Kota Policy Import Intents API
  phrasing_intents:
  - id: CreatePolicyImportIntent
    intent: Import an existing policy for an employee
    question: How do I bring an employee's existing policy into Kota?
  - id: ListPolicyImportIntents
    intent: List policy import intents
    question: Which employees have policy import intents in progress?
  - id: RetrievePolicyImportIntent
    intent: Get a policy import intent
    question: What status is a particular policy import intent in?
  phrasing_ops: 3
  slug: kota-policy-import-intents-api
- baseURL: https://api.kota.io
  baseurl_source: declared
  description: The providers API from Kota — 2 operation(s) for providers.
  name: Kota Providers API
  phrasing_intents:
  - id: list-providers
    intent: List payment providers
    question: Which payment providers are available in a given country?
  - id: retrieve-provider
    intent: Get a payment provider
    question: How do I look up one payment provider by its ID?
  phrasing_ops: 2
  slug: kota-providers-api
- baseURL: https://api.kota.io
  baseurl_source: declared
  description: The requirements API from Kota — 1 operation(s) for requirements.
  name: Kota Requirements API
  phrasing_intents:
  - id: get-requirement
    intent: Get a KYC requirement and its schema
    question: Has a particular KYC requirement been fulfilled yet?
  - id: submit-answers
    intent: Submit answers to a KYC requirement
    question: How do I answer the fields on a KYC requirement?
  phrasing_ops: 2
  slug: kota-requirements-api
- baseURL: https://api.kota.io
  baseurl_source: declared
  description: The webhooks API from Kota — 2 operation(s) for webhooks.
  name: Kota Webhooks API
  phrasing_intents:
  - id: list-webhook-endpoints
    intent: List webhook endpoints
    question: Which webhook endpoints are registered on my account?
  - id: retrieve-webhook-endpoint
    intent: Get a webhook endpoint
    question: How do I look up one webhook endpoint by its ID?
  phrasing_ops: 2
  slug: kota-webhooks-api
- baseURL: https://api.kota.io
  baseurl_source: declared
  description: The API Reference API from Kota — 0 operation(s) for api reference.
  name: Kota API Reference API
  slug: kota-api-reference-api
- baseURL: https://api.kota.io
  baseurl_source: declared
  description: The Types of events API from Kota — 0 operation(s) for types of events.
  name: Kota Types of events API
  slug: kota-types-of-events-api
- baseURL: https://api.kota.io
  baseurl_source: declared
  description: The Types of events V2 API from Kota — 0 operation(s) for types of events v2.
  name: Kota Types of events V2 API
  slug: kota-types-of-events-v2-api
artifact_total: 105
asyncapis:
- description: ''
  name: Kota Webhooks
  slug: kota-webhooks
collections:
- collection_type: postman
  name: API Reference Associated Persons API
  slug: postman-kota-associated-persons-api
- collection_type: postman
  name: API Reference Associated Persons associatedPersons API
  slug: postman-kota-associatedpersons-api
- collection_type: postman
  name: API Reference Associated Persons Contribution Reports API
  slug: postman-kota-contribution-reports-api
- collection_type: postman
  name: API Reference Associated Persons contributionReports API
  slug: postman-kota-contributionreports-api
- collection_type: postman
  name: API Reference Associated Persons Dependents Management Intents API
  slug: postman-kota-dependents-management-intents-api
- collection_type: postman
  name: API Reference Associated Persons dependentsManagementIntents API
  slug: postman-kota-dependentsmanagementintents-api
- collection_type: postman
  name: API Reference Associated Persons Embed Sessions API
  slug: postman-kota-embed-sessions-api
- collection_type: postman
  name: API Reference Associated Persons embedSessions API
  slug: postman-kota-embedsessions-api
- collection_type: postman
  name: API Reference Associated Persons employees API
  slug: postman-kota-employees-api
- collection_type: postman
  name: API Reference Associated Persons employers API
  slug: postman-kota-employers-api
- collection_type: postman
  name: API Reference Associated Persons Enrolment Intents API
  slug: postman-kota-enrolment-intents-api
- collection_type: postman
  name: API Reference Associated Persons enrolmentIntents API
  slug: postman-kota-enrolmentintents-api
- collection_type: postman
  name: API Reference Associated Persons events API
  slug: postman-kota-events-api
- collection_type: postman
  name: API Reference Associated Persons Group Policies API
  slug: postman-kota-group-policies-api
- collection_type: postman
  name: API Reference Associated Persons Group Policy Intents API
  slug: postman-kota-group-policy-intents-api
- collection_type: postman
  name: API Reference Associated Persons Group Quote Intents API
  slug: postman-kota-group-quote-intents-api
- collection_type: postman
  name: API Reference Associated Persons groupPolicies API
  slug: postman-kota-grouppolicies-api
- collection_type: postman
  name: API Reference Associated Persons groupPolicyIntents API
  slug: postman-kota-grouppolicyintents-api
- collection_type: postman
  name: API Reference Associated Persons groupQuoteIntents API
  slug: postman-kota-groupquoteintents-api
- collection_type: postman
  name: API Reference Associated Persons groups API
  slug: postman-kota-groups-api
- collection_type: postman
  name: API Reference Associated Persons Health Insurance API
  slug: postman-kota-health-insurance-api
- collection_type: postman
  name: API Reference Associated Persons healthInsurance API
  slug: postman-kota-healthinsurance-api
- collection_type: postman
  name: API Reference Associated Persons Hosted Sessions API
  slug: postman-kota-hosted-sessions-api
- collection_type: postman
  name: API Reference Associated Persons hostedSessions API
  slug: postman-kota-hostedsessions-api
- collection_type: postman
  name: API Reference Associated Persons plans API
  slug: postman-kota-plans-api
- collection_type: postman
  name: API Reference Associated Persons policies API
  slug: postman-kota-policies-api
- collection_type: postman
  name: API Reference Associated Persons Policy Amendment Intents API
  slug: postman-kota-policy-amendment-intents-api
- collection_type: postman
  name: API Reference Associated Persons Policy Import Intents API
  slug: postman-kota-policy-import-intents-api
- collection_type: postman
  name: API Reference Associated Persons policyAmendmentIntents API
  slug: postman-kota-policyamendmentintents-api
- collection_type: postman
  name: API Reference Associated Persons policyImportIntents API
  slug: postman-kota-policyimportintents-api
- collection_type: postman
  name: API Reference Associated Persons providers API
  slug: postman-kota-providers-api
- collection_type: postman
  name: API Reference Associated Persons requirements API
  slug: postman-kota-requirements-api
- collection_type: postman
  name: API Reference Associated Persons webhooks API
  slug: postman-kota-webhooks-api
- collection_type: open
  name: API Reference Associated Persons API
  slug: open-kota-associated-persons-api
- collection_type: open
  name: API Reference Associated Persons associatedPersons API
  slug: open-kota-associatedpersons-api
- collection_type: open
  name: API Reference Associated Persons Contribution Reports API
  slug: open-kota-contribution-reports-api
- collection_type: open
  name: API Reference Associated Persons contributionReports API
  slug: open-kota-contributionreports-api
- collection_type: open
  name: API Reference Associated Persons Dependents Management Intents API
  slug: open-kota-dependents-management-intents-api
- collection_type: open
  name: API Reference Associated Persons dependentsManagementIntents API
  slug: open-kota-dependentsmanagementintents-api
- collection_type: open
  name: API Reference Associated Persons Embed Sessions API
  slug: open-kota-embed-sessions-api
- collection_type: open
  name: API Reference Associated Persons embedSessions API
  slug: open-kota-embedsessions-api
- collection_type: open
  name: API Reference Associated Persons employees API
  slug: open-kota-employees-api
- collection_type: open
  name: API Reference Associated Persons employers API
  slug: open-kota-employers-api
- collection_type: open
  name: API Reference Associated Persons Enrolment Intents API
  slug: open-kota-enrolment-intents-api
- collection_type: open
  name: API Reference Associated Persons enrolmentIntents API
  slug: open-kota-enrolmentintents-api
- collection_type: open
  name: API Reference Associated Persons events API
  slug: open-kota-events-api
- collection_type: open
  name: API Reference Associated Persons Group Policies API
  slug: open-kota-group-policies-api
- collection_type: open
  name: API Reference Associated Persons Group Policy Intents API
  slug: open-kota-group-policy-intents-api
- collection_type: open
  name: API Reference Associated Persons Group Quote Intents API
  slug: open-kota-group-quote-intents-api
- collection_type: open
  name: API Reference Associated Persons groupPolicies API
  slug: open-kota-grouppolicies-api
- collection_type: open
  name: API Reference Associated Persons groupPolicyIntents API
  slug: open-kota-grouppolicyintents-api
- collection_type: open
  name: API Reference Associated Persons groupQuoteIntents API
  slug: open-kota-groupquoteintents-api
- collection_type: open
  name: API Reference Associated Persons groups API
  slug: open-kota-groups-api
- collection_type: open
  name: API Reference Associated Persons Health Insurance API
  slug: open-kota-health-insurance-api
- collection_type: open
  name: API Reference Associated Persons healthInsurance API
  slug: open-kota-healthinsurance-api
- collection_type: open
  name: API Reference Associated Persons Hosted Sessions API
  slug: open-kota-hosted-sessions-api
- collection_type: open
  name: API Reference Associated Persons hostedSessions API
  slug: open-kota-hostedsessions-api
- collection_type: open
  name: API Reference Associated Persons plans API
  slug: open-kota-plans-api
- collection_type: open
  name: API Reference Associated Persons policies API
  slug: open-kota-policies-api
- collection_type: open
  name: API Reference Associated Persons Policy Amendment Intents API
  slug: open-kota-policy-amendment-intents-api
- collection_type: open
  name: API Reference Associated Persons Policy Import Intents API
  slug: open-kota-policy-import-intents-api
- collection_type: open
  name: API Reference Associated Persons policyAmendmentIntents API
  slug: open-kota-policyamendmentintents-api
- collection_type: open
  name: API Reference Associated Persons policyImportIntents API
  slug: open-kota-policyimportintents-api
- collection_type: open
  name: API Reference Associated Persons providers API
  slug: open-kota-providers-api
- collection_type: open
  name: API Reference Associated Persons requirements API
  slug: open-kota-requirements-api
- collection_type: open
  name: API Reference Associated Persons webhooks API
  slug: open-kota-webhooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/kota/plans/kota-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kota-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/kota/capabilities/kota-capability-edges.yml
  title: Kota Business Capability Map
  type: CapabilityMap
  url: capabilities/kota-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/kota/overview
- group: agent
  href: https://artifacts.apis.io/kota/agentic-access/kota-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kota-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/kota/security/kota-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kota-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kota/security/kota-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kota-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/kota/authentication/kota-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kota-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.kota.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.kota.io/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.kota.io/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://docs.kota.io/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.kota.io/getting-started
- group: operate
  title: ''
  type: Support
  url: https://help.kota.io/en/
- group: company
  title: ''
  type: Blog
  url: https://www.kota.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.kota.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.kota.io/demo
- group: start
  title: ''
  type: Login
  url: https://my.kota.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kota.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kota.io/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://www.kota.io/security
- group: auth
  title: ''
  type: Compliance
  url: https://trust.kota.io/
- group: auth
  href: https://artifacts.apis.io/kota/security/kota-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/kota-trust-center.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.kota.io/changelog
- group: operate
  href: https://artifacts.apis.io/kota/changelog/kota-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/kota-changelog.yml
- group: design
  href: https://artifacts.apis.io/kota/conventions/kota-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kota-conventions.yml
- group: design
  href: https://artifacts.apis.io/kota/conventions/kota-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/kota-conventions.yml
- group: design
  href: https://artifacts.apis.io/kota/errors/kota-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kota-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kota/lifecycle/kota-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kota-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/kota/conformance/kota-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kota-conformance.yml
- group: design
  href: https://artifacts.apis.io/kota/data-model/kota-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kota-data-model.yml
- group: design
  href: https://artifacts.apis.io/kota/asyncapi/kota-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/kota-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/kota/mcp/kota-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/kota-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kota/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/kota/llms/kota-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kota-llms.txt
- group: agent
  href: https://artifacts.apis.io/kota/well-known/kota-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kota-well-known.yml
- group: build
  href: https://artifacts.apis.io/kota/packages/kota-packages.yml
  title: ''
  type: Packages
  url: packages/kota-packages.yml
- group: build
  href: https://artifacts.apis.io/kota/packages/kota-packages.yml
  title: ''
  type: SDKs
  url: packages/kota-packages.yml
- group: start
  href: https://artifacts.apis.io/kota/sandbox/kota-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/kota-sandbox.yml
- group: design
  href: https://artifacts.apis.io/kota/components/kota-components.yml
  title: ''
  type: Components
  url: components/kota-components.yml
- group: other
  href: https://artifacts.apis.io/kota/overlays/kota-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kota-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/kota/overlays/kota-api-reference-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kota-api-reference-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/kota/terms/kota-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kota-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kota/privacy/kota-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kota-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kota/compliance/kota-compliance.yml
  title: ''
  type: Attestations
  url: compliance/kota-compliance.yml
- group: other
  href: https://artifacts.apis.io/kota/eligibility/kota-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kota-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/kota/ai-preferences/kota-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/kota-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/kota/data-license/kota-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kota-data-license.yml
created: '2026-07-17'
description: Kota is a Dublin-headquartered employee benefits platform that gives payroll, HR and employer-of-record platforms embedded access to health insurance, workplace pensions, life assurance, flexible benefits and spend cards across Ireland, the UK, Spain and other markets. Kota Embedded is sold as three developer products — a Hosted redirect experience, an Embed JavaScript SDK (Kota.js) that drops themed employer and employee benefit UIs into a partner platform, and a full REST API for building a completely custom benefits journey. The Kota API is an OpenAPI 3.1 contract at api.kota.io covering employers, employees, groups, group policies, policies, plans, health insurance quotes and offers, contribution reports, associated persons/dependents, and a family of intent resources (group quote, group policy, enrolment, dependents management, policy amendment, policy import) that model each step of the benefits lifecycle. Authentication is API key bearer tokens with pk_test_/pk_live_
  prefixes, POST requests accept an Idempotency-Key header, errors conform to RFC 9457 Problem Details, and a large webhook catalog (v1 and v2 event families) publishes employer, employee, group, policy, quote and contribution-report state changes.
finops:
- has_sources: true
  method: derived
  name: Kota Finops
  primary_unit: employee monthly platform fee
  service_category: ''
  slug: kota-finops
  template: false
image: https://www.kota.io/favicon.ico
layout: provider
modified: '2026-07-19'
name: Kota
nav: Providers
network: true
overview: 'Kota publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Associated Persons API, Contribution Reports API, Dependents Management Intents API, and 21 more. Tagged areas include Company, Fintech, Insurance, Employee Benefits, and Health Insurance.


  The Kota catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Kota''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 40 more developer resources.'
plans:
- name: Kota Plans Pricing
  plan_count: 3
  slug: kota-plans-pricing
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Kota API Rules
  rule_count: 49
  severity_counts:
    error: 39
    hint: 0
    info: 2
    warn: 8
  slug: kota-rules
score:
  band: strong
  composite: 63.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 16.6
      score: 27.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.94
  coverage:
    artifact_dirs: 41
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 18.2
    contract_quality: 65.3
    developer_ergonomics: 72.7
    discoverability: 71.7
    operational_transparency: 31.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - ireland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 63.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 83.3
      total: 24
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 27.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kota/kota-2026-07-25T224240.png
security:
- kind: authentication
  name: Kota Authentication
  slug: kota-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Kota Domain Security
  slug: kota-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Kota Vulnerability Disclosure
  slug: kota-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Kota Trust Center
  slug: kota-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
skill_count: 6
skills:
- name: Consume Kota events and webhooks
  slug: kota-consume-events-and-webhooks
  url: https://artifacts.apis.io/kota/skills/kota-consume-events-and-webhooks.md
- name: Embed the Kota benefits UI
  slug: kota-embed-benefits-ui
  url: https://artifacts.apis.io/kota/skills/kota-embed-benefits-ui.md
- name: Enrol an employee and manage dependants
  slug: kota-enrol-employee-with-dependants
  url: https://artifacts.apis.io/kota/skills/kota-enrol-employee-with-dependants.md
- name: Quote and activate a group policy
  slug: kota-quote-and-activate-group-policy
  url: https://artifacts.apis.io/kota/skills/kota-quote-and-activate-group-policy.md
- name: Reconcile and finalize contribution reports
  slug: kota-reconcile-contribution-reports
  url: https://artifacts.apis.io/kota/skills/kota-reconcile-contribution-reports.md
- name: Sync employers and employees to Kota
  slug: kota-sync-employers-and-employees
  url: https://artifacts.apis.io/kota/skills/kota-sync-employers-and-employees.md
slug: kota
tags:
- Company
- Fintech
- Insurance
- Employee Benefits
- Health Insurance
- Pensions
- Insurtech
- Embedded Finance
- Human Resources
- Payroll
website: https://www.kota.io/
---
