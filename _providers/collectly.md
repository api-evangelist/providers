---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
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
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 24.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 36
  human_in_the_loop: 0
  name: Collectly Agentic Access
  operation_count: 71
  slug: collectly-agentic-access
  summary_line: 71 operations · 36 acting
api_count: 2
apis:
- baseURL: https://app.collectly.co/api/partners/v1
  baseurl_source: declared
  description: The appointments API from Collectly — 2 operation(s) for appointments.
  name: Collectly Appointments API
  phrasing_intents:
  - id: getPracticesByPracticeIdAppointments
    intent: List appointments at a practice
    question: What appointments are scheduled at a practice?
  - id: postPracticesByPracticeIdAppointments
    intent: Create an appointment at a practice
    question: How do I schedule an appointment at a practice?
  - id: getPracticesByPracticeIdAppointmentsByAppointments
    intent: Get one appointment at a practice
    question: How do I look up a single appointment at a practice?
  - id: patchPracticesByPracticeIdAppointmentsByAppointments
    intent: Update an appointment at a practice
    question: How do I change an appointment at a practice?
  phrasing_ops: 4
  slug: collectly-appointments-api
- baseURL: https://app.collectly.co/api/partners/v1
  baseurl_source: declared
  description: The company_api_login API from Collectly — 1 operation(s) for company_api_login.
  name: Collectly Company API Login API
  phrasing_intents:
  - id: postLogin
    intent: Get an API token for a company
    question: How do I get an API token for my company?
  phrasing_ops: 1
  slug: collectly-company-api-login-api
- baseURL: https://app.collectly.co/api/partners/v1
  baseurl_source: declared
  description: The company API from Collectly — 1 operation(s) for company.
  name: Collectly Company API
  phrasing_intents:
  - id: getCompany
    intent: Get information about the current company
    question: What company details can I see for the account I'm calling from?
  phrasing_ops: 1
  slug: collectly-company-api
- baseURL: https://app.collectly.co/api/partners/v1
  baseurl_source: declared
  description: The insurance_companies API from Collectly — 2 operation(s) for insurance_companies.
  name: Collectly Insurance Companies API
  phrasing_intents:
  - id: getPracticesByPracticeIdInsuranceCompanies
    intent: List insurance companies for a practice
    question: Which insurance companies are set up for a practice?
  - id: postPracticesByPracticeIdInsuranceCompanies
    intent: Add an insurance company to a practice
    question: How do I add an insurance company to a practice?
  - id: getPracticesByPracticeIdInsuranceCompaniesByInsuranceCompanies
    intent: Get one insurance company for a practice
    question: What are the details of a single insurance company in a practice?
  - id: patchPracticesByPracticeIdInsuranceCompaniesByInsuranceCompanies
    intent: Update an insurance company in a practice
    question: How do I rename an insurance company in a practice?
  phrasing_ops: 4
  slug: collectly-insurance-companies-api
- baseURL: https://app.collectly.co/api/partners/v1
  baseurl_source: declared
  description: The insurance_policies API from Collectly — 2 operation(s) for insurance_policies.
  name: Collectly Insurance Policies API
  phrasing_intents:
  - id: getPracticesByPracticeIdInsurancePolicies
    intent: List a practice's patient insurance policies
    question: Which patient insurance policies does a practice cover?
  - id: postPracticesByPracticeIdInsurancePolicies
    intent: Add an insurance policy to a patient
    question: How do I add a patient's insurance card to their profile?
  - id: deletePracticesByPracticeIdInsurancePoliciesByInsurancePolicies
    intent: Archive an insurance policy
    question: How do I remove an insurance policy from a patient's profile?
  - id: getPracticesByPracticeIdInsurancePoliciesByInsurancePolicies
    intent: Get one insurance policy
    question: What company and member ID are on a specific insurance policy?
  - id: patchPracticesByPracticeIdInsurancePoliciesByInsurancePolicies
    intent: Update an insurance policy
    question: Can I change the member ID on an existing insurance policy?
  phrasing_ops: 5
  slug: collectly-insurance-policies-api
- baseURL: https://app.collectly.co/api/partners/v1
  baseurl_source: declared
  description: The locations API from Collectly — 2 operation(s) for locations.
  name: Collectly Locations API
  phrasing_intents:
  - id: getPracticesByPracticeIdLocations
    intent: List a practice's locations
    question: Which locations belong to a practice?
  - id: postPracticesByPracticeIdLocations
    intent: Create a location for a practice
    question: How do I add a new location to a practice?
  - id: getPracticesByPracticeIdLocationsByLocations
    intent: Get one location
    question: How do I look up a single location?
  - id: patchPracticesByPracticeIdLocationsByLocations
    intent: Update a location
    question: Can I change a location's address?
  phrasing_ops: 4
  slug: collectly-locations-api
- baseURL: https://app.collectly.co/api/partners/v1
  baseurl_source: declared
  description: The patient_checkout API from Collectly — 1 operation(s) for patient_checkout.
  name: Collectly Patient Checkout API
  phrasing_intents:
  - id: deletePracticesByPracticeIdPatientsByPatientIdCheckoutByPatientCheckout
    intent: Interrupt a patient's checkout
    question: How do I stop a patient from checking out right now?
  phrasing_ops: 1
  slug: collectly-patient-checkout-api
- baseURL: https://app.collectly.co/api/partners/v1
  baseurl_source: declared
  description: The patient_checkout__lookup API from Collectly — 1 operation(s) for patient_checkout__lookup.
  name: Collectly Patient Checkout Lookup API
  phrasing_intents:
  - id: postPatientLookup
    intent: Look up a patient by external ID
    question: How do I find a patient's collectly ID from their EHR ID?
  phrasing_ops: 1
  slug: collectly-patient-checkout-lookup-api
- baseURL: https://app.collectly.co/api/partners/v1
  baseurl_source: declared
  description: The patient_forms API from Collectly — 3 operation(s) for patient_forms.
  name: Collectly Patient Forms API
  phrasing_intents:
  - id: getPatientForms
    intent: List patient consent forms
    question: Which consent forms have patients signed?
  - id: postPatientForms
    intent: Save a patient's consent form
    question: How do I save a new patient's consent form with a card?
  - id: getPatientFormsByPatientForms
    intent: Get a patient consent form
    question: What are the details of one patient consent form?
  - id: postPatientFormsByPatientFormsSign
    intent: Sign a patient consent form
    question: How do I sign a patient's consent form with a card?
  phrasing_ops: 4
  slug: collectly-patient-forms-api
- baseURL: https://app.collectly.co/api/partners/v1
  baseurl_source: declared
  description: The patients API from Collectly — 2 operation(s) for patients.
  name: Collectly Patients API
  phrasing_intents:
  - id: getPracticesByPracticeIdPatients
    intent: List patients in a practice
    question: How do I list all patients in a practice?
  - id: postPracticesByPracticeIdPatients
    intent: Create a patient
    question: How do I add a new patient to a practice?
  - id: getPracticesByPracticeIdPatientsByPatients
    intent: Get one patient
    question: How do I look up a single patient by ID?
  - id: patchPracticesByPracticeIdPatientsByPatients
    intent: Edit a patient
    question: How do I update a patient's phone number or balance?
  phrasing_ops: 4
  slug: collectly-patients-api
- baseURL: https://app.collectly.co/api/partners/v1
  baseurl_source: declared
  description: The payment_method_charge API from Collectly — 1 operation(s) for payment_method_charge.
  name: Collectly Payment Method Charge API
  phrasing_intents:
  - id: postPracticesByPracticeIdPatientsByPatientIdPaymentMethodsByPaymentMethodsCharge
    intent: Charge a patient's saved card
    question: How do I bill a patient's saved card for an open balance in Collectly?
  phrasing_ops: 1
  slug: collectly-payment-method-charge-api
- baseURL: https://app.collectly.co/api/partners/v1
  baseurl_source: declared
  description: The payment_methods API from Collectly — 2 operation(s) for payment_methods.
  name: Collectly Payment Methods API
  phrasing_intents:
  - id: getPracticesByPracticeIdPatientsByPatientIdPaymentMethods
    intent: List a patient's payment methods
    question: Which saved payment methods does a patient have?
  - id: deletePracticesByPracticeIdPatientsByPatientIdPaymentMethodsByPaymentMethods
    intent: Delete a patient payment method
    question: How do I remove a saved card from a patient?
  - id: getPracticesByPracticeIdPatientsByPatientIdPaymentMethodsByPaymentMethods
    intent: Get one patient payment method
    question: How do I look up a single saved card for a patient?
  phrasing_ops: 3
  slug: collectly-payment-methods-api
- baseURL: https://app.collectly.co/api/partners/v1
  baseurl_source: declared
  description: The payment_methods_store API from Collectly — 1 operation(s) for payment_methods_store.
  name: Collectly Payment Methods Store API
  phrasing_intents:
  - id: postPracticesByPracticeIdPatientsByPatientIdPaymentMethods
    intent: Add a payment method for a patient
    question: How do I save a card on file for a patient?
  phrasing_ops: 1
  slug: collectly-payment-methods-store-api
- baseURL: https://app.collectly.co/api/partners/v1
  baseurl_source: declared
  description: The payment_methods_store_with_collectly_id API from Collectly — 1 operation(s) for payment_methods_store_with_collectly_id.
  name: Collectly Payment Methods Store With Collectly ID API
  phrasing_intents:
  - id: postPracticesByPracticeIdStorePaymentMethod
    intent: Store a patient's card for a practice
    question: How do I save a patient's card so a practice can bill them later?
  phrasing_ops: 1
  slug: collectly-payment-methods-store-with-collectly-id-api
- baseURL: https://app.collectly.co/api/partners/v1
  baseurl_source: declared
  description: The payment_plan_request API from Collectly — 1 operation(s) for payment_plan_request.
  name: Collectly Payment Plan Request API
  phrasing_intents:
  - id: postPracticesByPracticeIdPatientsByPatientIdPaymentPlansRequest
    intent: Request a payment plan for a patient
    question: How do I ask a patient to sign up for a payment plan?
  phrasing_ops: 1
  slug: collectly-payment-plan-request-api
- baseURL: https://app.collectly.co/api/partners/v1
  baseurl_source: declared
  description: The payment_plans API from Collectly — 2 operation(s) for payment_plans.
  name: Collectly Payment Plans API
  phrasing_intents:
  - id: getPracticesByPracticeIdPatientsByPatientIdPaymentPlans
    intent: List a patient's payment plans
    question: What payment plans does a patient have?
  - id: postPracticesByPracticeIdPatientsByPatientIdPaymentPlans
    intent: Create a patient payment plan
    question: How do I set up a payment plan for a patient?
  - id: deletePracticesByPracticeIdPatientsByPatientIdPaymentPlansByPaymentPlans
    intent: Cancel a patient payment plan
    question: How do I cancel a patient's active payment plan?
  - id: getPracticesByPracticeIdPatientsByPatientIdPaymentPlansByPaymentPlans
    intent: Get one patient payment plan
    question: What are the details of a specific patient payment plan?
  - id: patchPracticesByPracticeIdPatientsByPatientIdPaymentPlansByPaymentPlans
    intent: Update or reschedule a payment plan
    question: Can I change the installment amount on an existing payment plan?
  phrasing_ops: 5
  slug: collectly-payment-plans-api
- baseURL: https://app.collectly.co/api/partners/v1
  baseurl_source: declared
  description: The payments API from Collectly — 3 operation(s) for payments.
  name: Collectly Payments API
  phrasing_intents:
  - id: getPracticesByPracticeIdPayments
    intent: List a practice's payments
    question: What payments has a practice received?
  - id: postPracticesByPracticeIdPaymentsByPaymentIdRefund
    intent: Refund a payment
    question: Can I refund a patient's payment?
  - id: getPracticesByPracticeIdPaymentsByPayments
    intent: Get a practice payment
    question: What is the status of one payment?
  phrasing_ops: 3
  slug: collectly-payments-api
- baseURL: https://app.collectly.co/api/partners/v1
  baseurl_source: declared
  description: The practices API from Collectly — 3 operation(s) for practices.
  name: Collectly Practices API
  phrasing_intents:
  - id: getPractices
    intent: List practices
    question: Which practices are set up in Collectly?
  - id: postPractices
    intent: Create a practice
    question: How do I add a new practice?
  - id: getPracticesByPractices
    intent: Get a practice
    question: What are the details of one practice?
  - id: patchPracticesByPractices
    intent: Edit a practice
    question: How do I update a practice's phone number?
  - id: postPracticesByPracticesPostApplyPayment
    intent: Apply a payment to a practice's EHR
    question: How do I trigger a payment apply to a practice's connected EHR?
  phrasing_ops: 5
  slug: collectly-practices-api
- baseURL: https://app.collectly.co/api/partners/v1
  baseurl_source: declared
  description: The practices_info API from Collectly — 2 operation(s) for practices_info.
  name: Collectly Practices Info API
  phrasing_intents:
  - id: getPracticesInfo
    intent: List public practices info
    question: Which practices are available to the public?
  - id: getPracticesInfoByPracticesInfo
    intent: Get public practices info
    question: What does a specific practice contain?
  phrasing_ops: 2
  slug: collectly-practices-info-api
- baseURL: https://app.collectly.co/api/partners/v1
  baseurl_source: declared
  description: The providers API from Collectly — 2 operation(s) for providers.
  name: Collectly Providers API
  phrasing_intents:
  - id: getPracticesByPracticeIdProviders
    intent: List a practice's providers
    question: Which providers are set up for a practice?
  - id: postPracticesByPracticeIdProviders
    intent: Create a provider for a practice
    question: How do I add a new provider to a practice?
  - id: getPracticesByPracticeIdProvidersByProviders
    intent: Get one provider for a practice
    question: How do I look up a single provider in a practice?
  - id: patchPracticesByPracticeIdProvidersByProviders
    intent: Update a practice provider
    question: How do I change a provider's name in a practice?
  phrasing_ops: 4
  slug: collectly-providers-api
- baseURL: https://app.collectly.co/api/partners/v1
  baseurl_source: declared
  description: The statements API from Collectly — 2 operation(s) for statements.
  name: Collectly Statements API
  phrasing_intents:
  - id: getPracticesByPracticeIdPatientsByPatientIdStatement
    intent: Get a patient's current statement
    question: What does a patient owe on their current statement?
  - id: postPracticesByPracticeIdPatientsByPatientIdStatement
    intent: Post a patient's statement
    question: Can I post a complete statement instead of sending charges and payments separately?
  - id: getPracticesByPracticeIdPatientsByPatientIdStatementByStatements
    intent: Get a patient statement by statement ID
    question: Can I fetch one statement by its ID?
  phrasing_ops: 3
  slug: collectly-statements-api
- baseURL: https://app.collectly.co/api/partners/v1
  baseurl_source: declared
  description: The subscriptions API from Collectly — 2 operation(s) for subscriptions.
  name: Collectly Subscriptions API
  phrasing_intents:
  - id: getPracticesByPracticeIdPatientsByPatientIdSubscriptions
    intent: List a patient's subscriptions
    question: What subscriptions does a patient have set up with a billing provider?
  - id: postPracticesByPracticeIdPatientsByPatientIdSubscriptions
    intent: Start a new patient subscription
    question: How do I set up a recurring subscription for a patient?
  - id: deletePracticesByPracticeIdPatientsByPatientIdSubscriptionsBySubscriptions
    intent: Cancel a patient subscription
    question: How do I cancel a patient's recurring subscription?
  - id: getPracticesByPracticeIdPatientsByPatientIdSubscriptionsBySubscriptions
    intent: Get a patient subscription
    question: What are the details of one subscription for a patient?
  - id: patchPracticesByPracticeIdPatientsByPatientIdSubscriptionsBySubscriptions
    intent: Update a patient subscription
    question: Can I change the amount or billing cadence of an existing subscription?
  phrasing_ops: 5
  slug: collectly-subscriptions-api
- baseURL: https://app.collectly.co/api/partners/v1
  baseurl_source: declared
  description: The unmapped_patients API from Collectly — 2 operation(s) for unmapped_patients.
  name: Collectly Unmapped Patients API
  phrasing_intents:
  - id: getPracticesByPracticeIdUnmappedPatients
    intent: List unmapped patients
    question: Which patients have been created through the API but not yet mapped to an EHR?
  - id: postPracticesByPracticeIdUnmappedPatients
    intent: Create an unmapped patient
    question: How do I add a patient to the unmapped list before mapping them to an EHR?
  - id: getPracticesByPracticeIdUnmappedPatientsByUnmappedPatients
    intent: Get an unmapped patient
    question: What details are stored for one unmapped patient?
  - id: patchPracticesByPracticeIdUnmappedPatientsByUnmappedPatients
    intent: Map an unmapped patient to an EHR
    question: How do I map an unmapped patient to an EHR?
  phrasing_ops: 4
  slug: collectly-unmapped-patients-api
- baseURL: https://app.collectly.co/api/partners/v1
  baseurl_source: declared
  description: The users API from Collectly — 2 operation(s) for users.
  name: Collectly Users API
  phrasing_intents:
  - id: getUsers
    intent: List users
    question: How do I list all users in Collectly?
  - id: postUsers
    intent: Create a user
    question: How do I create a new user?
  - id: getUsersByUsers
    intent: Get a user
    question: How do I look up one user by ID?
  - id: patchUsersByUsers
    intent: Update a user
    question: How do I change a user's email or password?
  phrasing_ops: 4
  slug: collectly-users-api
artifact_total: 55
asyncapis:
- description: ''
  name: Collectly Webhooks
  slug: collectly-webhooks
common:
- group: other
  href: https://artifacts.apis.io/collectly/capabilities/collectly-capability-edges.yml
  title: Collectly Business Capability Map
  type: CapabilityMap
  url: capabilities/collectly-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/collectly/agentic-access/collectly-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/collectly-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/collectly/rules/collectly-rules.yml
  title: ''
  type: Spectral
  url: rules/collectly-rules.yml
- group: design
  href: https://artifacts.apis.io/collectly/json-ld/collectly-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/collectly-context.jsonld
- group: design
  href: https://artifacts.apis.io/collectly/vocabulary/collectly-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/collectly-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/collectly/lifecycle/collectly-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/collectly-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/collectly/hosts/collectly-hosts.yml
  title: ''
  type: Hosts
  url: hosts/collectly-hosts.yml
- group: other
  href: https://artifacts.apis.io/collectly/vendors/collectly-vendors.yml
  title: ''
  type: Vendors
  url: vendors/collectly-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.collectly.co/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.collectly.co/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.collectly.co/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.collectly.co/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.collectly.co/docs/implementation-guide
- group: company
  title: ''
  type: Blog
  url: https://www.collectly.co/blog
- group: start
  title: ''
  type: Login
  url: https://app.collectly.co/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.collectly.co/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.collectly.co/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://www.collectly.co/security-compliance
- group: auth
  href: https://artifacts.apis.io/collectly/security/collectly-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/collectly-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/collectly/security/collectly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/collectly-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/collectly/llms/collectly-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/collectly-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.collectly.co/
- group: commercial
  href: https://artifacts.apis.io/collectly/terms/collectly-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/collectly-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/collectly/privacy/collectly-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/collectly-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/collectly/compliance/collectly-compliance.yml
  title: ''
  type: Attestations
  url: compliance/collectly-compliance.yml
- group: other
  href: https://artifacts.apis.io/collectly/eligibility/collectly-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/collectly-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/collectly/data-license/collectly-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/collectly-data-license.yml
created: '2026-07-17'
description: Collectly is a healthtech company providing AI-powered revenue cycle automation for healthcare providers, spanning the full patient financial journey from insurance eligibility and cost estimation through point-of-service and post-visit payment collection. Its platform includes pre-visit intake automation, AI eligibility and benefits checks, AI cost estimation, point-of-service payments, post-visit billing automation, a payments platform, and an AI voice agent (Billie) for patient billing support. Collectly exposes a Partners API (JWT-authenticated, practice-scoped REST) covering practices, patients, appointments, providers, locations, insurance companies and policies, statements, payments, refunds, and subscriptions, plus embeddable patient portal / iframe components and outbound webhooks. Backed by Sapphire Ventures.
image: https://cdn.prod.website-files.com/69ba35b83a30189f9f939f89/69c40b30d5c3530eda3fe299_OpenGraph_Homepage_OG_1200x627px_2_BW20260325.png
json_schemas:
- name: Appointment
  property_count: 27
  slug: collectly-appointment
- name: Client
  property_count: 15
  slug: collectly-client
- name: ClientShort
  property_count: 10
  slug: collectly-client-short
- name: Company
  property_count: 11
  slug: collectly-company
- name: InsuranceCompany
  property_count: 5
  slug: collectly-insurance-company
- name: InsurancePolicy
  property_count: 20
  slug: collectly-insurance-policy
- name: Location
  property_count: 7
  slug: collectly-location
- name: PartnerLogin
  property_count: 2
  slug: collectly-partner-login
- name: PartnersAPISubscription
  property_count: 18
  slug: collectly-partners-apisubscription
- name: Patient_Checkout
  property_count: 36
  slug: collectly-patient-checkout
- name: PatientForm
  property_count: 19
  slug: collectly-patient-form
- name: PatientLookup
  property_count: 3
  slug: collectly-patient-lookup
- name: Patient
  property_count: 26
  slug: collectly-patient
- name: PaymentMethodCharge
  property_count: 3
  slug: collectly-payment-method-charge
- name: PaymentMethod
  property_count: 10
  slug: collectly-payment-method
- name: PaymentMethodStore
  property_count: 2
  slug: collectly-payment-method-store
- name: PaymentMethodStoreWithCollectlyId
  property_count: 3
  slug: collectly-payment-method-store-with-collectly-id
- name: PaymentPlanRequest
  property_count: 9
  slug: collectly-payment-plan-request
- name: PaymentPlan
  property_count: 13
  slug: collectly-payment-plan
- name: Payment
  property_count: 14
  slug: collectly-payment
- name: Provider
  property_count: 9
  slug: collectly-provider
- name: SnapshotPartner
  property_count: 11
  slug: collectly-snapshot-partner
- name: UnmappedPatient
  property_count: 8
  slug: collectly-unmapped-patient
- name: User
  property_count: 12
  slug: collectly-user
jsonld:
- class_count: 51
  name: Collectly Context
  property_count: 248
  slug: collectly-context
layout: provider
modified: '2026-07-18'
name: Collectly
nav: Providers
network: true
overview: 'Collectly publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Appointments API, Company API Login API, Company API, and 21 more. Tagged areas include Company, Health Tech, Revenue Cycle Management, Patient Payments, and Medical Billing.


  The Collectly catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Collectly''s developer surface includes documentation, API reference, getting-started guide, engineering blog, and 23 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Collectly API Rules
  rule_count: 11
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 2
  slug: collectly-rules
score:
  band: strong
  composite: 56.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 12.1
      score: 22.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.17
  coverage:
    artifact_dirs: 35
    catalog_earned: 59.2
    catalog_earned_first_party: 0.0
    catalog_gap: 55.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 35.6
    contract_quality: 67.7
    developer_ergonomics: 58.1
    discoverability: 73.2
    operational_transparency: 28.6
  previous_composite: 56.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 24
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/collectly/collectly-2026-07-25T210051.png
security:
- kind: authentication
  name: Collectly Authentication
  slug: collectly-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Collectly Domain Security
  slug: collectly-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Collectly Trust Center
  slug: collectly-trust-center
  summary_line: HITRUST i1 Validated, SOC 2 Type 2, PCI DSS Level 1, HIPAA (Business Associate)
slug: collectly
tags:
- Company
- Health Tech
- Revenue Cycle Management
- Patient Payments
- Medical Billing
- Payments
- Healthcare
- Insurance Eligibility
website: https://www.collectly.co/
---
