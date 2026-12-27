---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - scopes
  - security
  - sandbox
  trial: false
  try_now: true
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Independence Blue Cross Agentic Access
  operation_count: 120
  slug: independence-blue-cross-agentic-access
  summary_line: 120 operations
api_count: 4
apis:
- description: 'Monthly machine-readable JSON files published under 45 CFR Part Â§147.211 / the Transparency in Coverage rule for three carrier brands operated by Independence Blue Cross: Keystone Health Plan East, Q'
  name: Independence Blue Cross Transparency In Coverage Data
  slug: transparency-in-coverage
- baseURL: https://eapics.ibx.com/formulary/v1/fhir
  baseurl_source: declared
  conformant_ops: 0
  description: Public Da Vinci USDF FHIR R4 drug formulary resources.
  name: Independence Blue Cross Formulary API
  phrasing_intents:
  - id: getFormularyV1FhirMetadata
    intent: Get the formulary FHIR Capability Statement
    question: Where can I read the FHIR Capability Statement for the formulary?
  - id: getFormularyV1FhirList
    intent: List formulary FHIR resources
    question: How do I list the formulary FHIR resources?
  - id: getFormularyV1FhirListByRid
    intent: Get a formulary FHIR resource by ID
    question: How do I read one formulary FHIR resource by its ID?
  - id: getFormularyV1FhirMedicationKnowledge
    intent: Search formulary medications
    question: Which drugs are on a particular formulary tier?
  - id: getFormularyV1FhirMedicationKnowledgeByRid
    intent: Get a formulary medication by ID
    question: How do I read one formulary medication by its ID?
  - id: get_metadata
    intent: Get the formulary Capability Statement
    question: What does the formulary Capability Statement say?
  - id: get_List
    intent: Search the formulary list
    question: Where do I find the formulary list?
  - id: get_List_rid
    intent: Read a formulary List by ID
    question: How do I read a formulary List by its ID?
  phrasing_ops: 10
  slug: independence-blue-cross-formulary-api
- baseURL: https://eapics.ibx.com/patient/v1/fhir
  baseurl_source: declared
  conformant_ops: 0
  description: FHIR R4 Patient Access resources for member-authorized access.
  name: Independence Blue Cross Patient Access API
  phrasing_intents:
  - id: getPatientV1FhirMetadata
    intent: Get the FHIR server metadata
    question: What FHIR capabilities does the patient access API advertise?
  - id: getPatientV1FhirWellKnownSmartConfiguration
    intent: Get the SMART on FHIR configuration
    question: What SMART on FHIR configuration does the patient API publish?
  - id: getPatientV1FhirPatient
    intent: Find a patient by name or birthdate
    question: How do I find a patient's record by name or birthdate?
  - id: getPatientV1FhirPatientByRid
    intent: Get a patient by FHIR resource id
    question: How do I fetch a patient record when I already have its FHIR resource id?
  - id: getPatientV1FhirCoverage
    intent: Look up a patient's insurance coverage (FHIR)
    question: Can I find a patient's insurance coverage with a FHIR resource id?
  - id: getPatientV1FhirOrganization
    intent: Search patient-facing organizations
    question: How do I find hospitals or clinics a patient has been treated at?
  - id: getPatientV1FhirOrganizationByRid
    intent: Get an organization by FHIR resource id
    question: How do I fetch an organization record when I already have its FHIR resource id?
  - id: getPatientV1FhirPractitioner
    intent: Find a healthcare provider
    question: How do I find a doctor by name?
  phrasing_ops: 76
  slug: independence-blue-cross-patient-access-api
- baseURL: https://eapics.ibx.com/provider/v1/fhir
  baseurl_source: declared
  description: Public Da Vinci Plan-Net FHIR R4 provider directory resources.
  name: Independence Blue Cross Provider Directory API
  slug: independence-blue-cross-provider-directory-api
artifact_total: 71
collections:
- collection_type: postman
  name: Independence Blue Cross Drug FHIR Formulary API
  slug: postman-independence-blue-cross-formulary-api
- collection_type: postman
  name: Independence Blue Cross Drug FHIR Formulary Patient Access API
  slug: postman-independence-blue-cross-patient-access-api
- collection_type: postman
  name: Independence Blue Cross Drug FHIR Formulary Provider Directory API
  slug: postman-independence-blue-cross-provider-directory-api
- collection_type: open
  name: Independence Blue Cross Drug FHIR Formulary API
  slug: open-independence-blue-cross-formulary-api
- collection_type: open
  name: Independence Blue Cross Drug Formulary FHIR API
  slug: open-independence-blue-cross-formulary
- collection_type: open
  name: Independence Blue Cross Drug FHIR Formulary Patient Access API
  slug: open-independence-blue-cross-patient-access-api
- collection_type: open
  name: Independence Blue Cross Patient Access FHIR API
  slug: open-independence-blue-cross-patient
- collection_type: open
  name: Independence Blue Cross Drug FHIR Formulary Provider Directory API
  slug: open-independence-blue-cross-provider-directory-api
- collection_type: open
  name: Independence Blue Cross Provider Directory FHIR API
  slug: open-independence-blue-cross-provider
common:
- group: design
  href: https://artifacts.apis.io/independence-blue-cross/rules/independence-blue-cross-rules.yml
  title: ''
  type: Spectral
  url: rules/independence-blue-cross-rules.yml
- group: design
  href: https://artifacts.apis.io/independence-blue-cross/rules/independence-blue-cross-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/independence-blue-cross-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/independence-blue-cross/json-ld/independence-blue-cross-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/independence-blue-cross-context.jsonld
- group: operate
  href: https://artifacts.apis.io/independence-blue-cross/lifecycle/independence-blue-cross-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/independence-blue-cross-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/independence-blue-cross/hosts/independence-blue-cross-hosts.yml
  title: ''
  type: Hosts
  url: hosts/independence-blue-cross-hosts.yml
- group: other
  href: https://artifacts.apis.io/independence-blue-cross/vendors/independence-blue-cross-vendors.yml
  title: ''
  type: Vendors
  url: vendors/independence-blue-cross-vendors.yml
- group: other
  href: https://artifacts.apis.io/independence-blue-cross/capabilities/independence-blue-cross-capability-edges.yml
  title: Independence Blue Cross Business Capability Map
  type: CapabilityMap
  url: capabilities/independence-blue-cross-capability-edges.yml
- group: docs
  href: https://artifacts.apis.io/independence-blue-cross/openapi/_original/independence-blue-cross-cms-swagger.json
  title: ''
  type: Swagger
  url: openapi/_original/independence-blue-cross-cms-swagger.json
- group: agent
  href: https://artifacts.apis.io/independence-blue-cross/llms/independence-blue-cross-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/independence-blue-cross-llms.txt
- group: agent
  href: https://artifacts.apis.io/independence-blue-cross/well-known/independence-blue-cross-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/independence-blue-cross-well-known.yml
- group: agent
  href: https://artifacts.apis.io/independence-blue-cross/mcp/independence-blue-cross-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/independence-blue-cross-mcp.yml
- group: design
  href: https://artifacts.apis.io/independence-blue-cross/conformance/independence-blue-cross-conformance.yml
  title: ''
  type: Conformance
  url: conformance/independence-blue-cross-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.ibx.com/privacy-policy/hipaa-compliance.html
- group: design
  href: https://artifacts.apis.io/independence-blue-cross/errors/independence-blue-cross-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/independence-blue-cross-problem-types.yml
- group: design
  href: https://artifacts.apis.io/independence-blue-cross/lifecycle/independence-blue-cross-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/independence-blue-cross-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/independence-blue-cross/conventions/independence-blue-cross-conventions.yml
  title: ''
  type: Conventions
  url: conventions/independence-blue-cross-conventions.yml
- group: design
  href: https://artifacts.apis.io/independence-blue-cross/data-model/independence-blue-cross-data-model.yml
  title: ''
  type: DataModel
  url: data-model/independence-blue-cross-data-model.yml
- group: start
  href: https://artifacts.apis.io/independence-blue-cross/sandbox/independence-blue-cross-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/independence-blue-cross-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/independence-blue-cross/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://www.ibx.com/developer-resources/index.html
- group: operate
  title: ''
  type: Support
  url: https://www.ibx.com/contact-us/index.html
- group: build
  href: https://artifacts.apis.io/independence-blue-cross/examples/independence-blue-cross-patient-read-example.json
  title: ''
  type: Examples
  url: examples/independence-blue-cross-patient-read-example.json
- group: build
  href: https://artifacts.apis.io/independence-blue-cross/examples/independence-blue-cross-coverage-search-example.json
  title: ''
  type: Examples
  url: examples/independence-blue-cross-coverage-search-example.json
- group: build
  href: https://artifacts.apis.io/independence-blue-cross/examples/independence-blue-cross-explanation-of-benefit-search-example.json
  title: ''
  type: Examples
  url: examples/independence-blue-cross-explanation-of-benefit-search-example.json
- group: build
  href: https://artifacts.apis.io/independence-blue-cross/examples/independence-blue-cross-practitioner-search-example.json
  title: ''
  type: Examples
  url: examples/independence-blue-cross-practitioner-search-example.json
- group: build
  href: https://artifacts.apis.io/independence-blue-cross/examples/independence-blue-cross-organization-search-example.json
  title: ''
  type: Examples
  url: examples/independence-blue-cross-organization-search-example.json
- group: build
  href: https://artifacts.apis.io/independence-blue-cross/examples/independence-blue-cross-medication-knowledge-search-example.json
  title: ''
  type: Examples
  url: examples/independence-blue-cross-medication-knowledge-search-example.json
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/independence-blue-cross/overview
- group: agent
  href: https://artifacts.apis.io/independence-blue-cross/agentic-access/independence-blue-cross-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/independence-blue-cross-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/independence-blue-cross/security/independence-blue-cross-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/independence-blue-cross-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/independence-blue-cross/authentication/independence-blue-cross-authentication.yml
  title: ''
  type: Authentication
  url: authentication/independence-blue-cross-authentication.yml
- group: auth
  href: https://artifacts.apis.io/independence-blue-cross/scopes/independence-blue-cross-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/independence-blue-cross-scopes.yml
- group: start
  title: ''
  type: Portal
  url: https://devportal.ibx.com/
- group: company
  title: ''
  type: Website
  url: https://www.ibx.com
- group: docs
  title: ''
  type: Documentation
  url: https://devportal.ibx.com/documentation/
- group: docs
  title: ''
  type: Swagger
  url: https://www.ibx.com/scripts/custom/swagger/cmsSwagger.json
- group: auth
  title: ''
  type: Authentication
  url: https://eapics.ibx.com/patient/v1/fhir/.well-known/smart-configuration
- group: other
  title: ''
  type: Registration
  url: https://devportal.ibx.com/cmssignin/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ibx.com/htdocs/custom/tnc/Developer%20Portal%20TandC.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ibx.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://www.ibx.com/login
- group: other
  title: ''
  type: CMSFinalRule
  url: https://www.cms.gov/priorities/key-initiatives/burden-reduction/interoperability
- group: other
  title: ''
  type: CARINBlueButton
  url: https://hl7.org/fhir/us/carin-bb/history.html
- group: other
  title: ''
  type: DaVinciPDex
  url: https://hl7.org/fhir/us/davinci-pdex/history.html
- group: commercial
  title: ''
  type: DaVinciPlanNet
  url: http://hl7.org/fhir/us/davinci-pdex-plan-net/ImplementationGuide/hl7.fhir.us.davinci-pdex-plan-net
- group: other
  title: ''
  type: DaVinciUSDF
  url: http://hl7.org/fhir/us/davinci-drug-formulary/ImplementationGuide/hl7.fhir.us.davinci-drug-formulary
- group: other
  title: ''
  type: USCore
  url: https://hl7.org/fhir/us/core/STU3.1.1/
- group: other
  title: ''
  type: SMARTAppLaunch
  url: https://hl7.org/fhir/smart-app-launch/1.0.0/
- group: other
  title: ''
  type: Affiliates
  url: https://www.ibx.com/about-us/affiliates
- group: operate
  title: ''
  type: ContactUs
  url: mailto:AppOnboardingSupport@ibx.com
- group: operate
  title: ''
  type: ContactSupport
  url: https://www.ibx.com/contact-us
- group: company
  title: ''
  type: NewsBlog
  url: https://news.ibx.com/
- group: other
  title: ''
  type: TransparencyInCoverage
  url: https://www.ibx.com/resources/for-members/transparency-in-coverage.html
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/ibx
- group: company
  title: ''
  type: Twitter
  url: https://www.twitter.com/ibx
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/ibxphilly
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/ibxfearless/
- group: other
  title: ''
  type: Pinterest
  url: https://pinterest.com/IBXBlueCross/
- group: other
  title: ''
  type: AntiFraud
  url: https://www.ibx.com/anti-fraud
- group: commercial
  href: https://artifacts.apis.io/independence-blue-cross/plans/independence-blue-cross-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/independence-blue-cross-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/independence-blue-cross/rate-limits/independence-blue-cross-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/independence-blue-cross-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/independence-blue-cross/finops/independence-blue-cross-finops.yml
  title: ''
  type: FinOps
  url: finops/independence-blue-cross-finops.yml
- group: design
  href: https://artifacts.apis.io/independence-blue-cross/vocabulary/independence-blue-cross-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/independence-blue-cross-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/independence-blue-cross/json-ld/independence-blue-cross-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/independence-blue-cross-context.jsonld
- group: design
  href: https://artifacts.apis.io/independence-blue-cross/json-structure/independence-blue-cross-health-plan-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/independence-blue-cross-health-plan-structure.json
- group: company
  title: ''
  type: Blog
  url: https://news.ibx.com/feed/
- group: commercial
  href: https://artifacts.apis.io/independence-blue-cross/terms/independence-blue-cross-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/independence-blue-cross-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/independence-blue-cross/privacy/independence-blue-cross-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/independence-blue-cross-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/independence-blue-cross/compliance/independence-blue-cross-compliance.yml
  title: ''
  type: Attestations
  url: compliance/independence-blue-cross-compliance.yml
- group: other
  href: https://artifacts.apis.io/independence-blue-cross/eligibility/independence-blue-cross-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/independence-blue-cross-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/independence-blue-cross/ai-preferences/independence-blue-cross-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/independence-blue-cross-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/independence-blue-cross/data-license/independence-blue-cross-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/independence-blue-cross-data-license.yml
created: '2024-01-01'
description: 'Independence Blue Cross (IBX) is the Blue Cross Blue Shield Association licensee for southeastern Pennsylvania (Bucks, Chester, Delaware, Montgomery, and Philadelphia counties) and a subsidiary of Independence Health Group, Inc., the parent holding company that consolidated IBX, AmeriHealth (commercial, including AmeriHealth New Jersey and the AmeriHealth Administrators TPA business), and the AmeriHealth Caritas family of Medicaid managed care plans in 2013. The company has called Philadelphia home for more than 85 years, serves nearly three million members directly, and — through Independence Health Group — supports roughly nine million covered lives across commercial, Medicare Advantage, Medicaid, CHIP, dental, vision, and behavioral health lines of business. Independence Health Group reported consolidated revenue of $36.3 billion for 2025. To satisfy the CMS Interoperability and Patient Access final rule (CMS-9115-F), IBX publishes three HL7 FHIR R4 (4.0.1) APIs from its
  `eapics.ibx.com` gateway and developer portal at `devportal.ibx.com`: a SMART-on-FHIR / OAuth 2.0 secured Patient Access API for Medicare Advantage and Keystone HMO CHIP members, a public Da Vinci PDex Plan-Net Provider Directory API, and a public Da Vinci US Drug Formulary (USDF) API. The provider also publishes monthly Transparency in Coverage machine-readable files (in-network rates, allowed amounts, prescription drugs) for three carrier brands — Keystone Health Plan East, QCC Insurance Company, and Independence Assurance Co, Inc.'
examples:
- key_count: 6
  name: Independence Blue Cross Coverage Search Example
  slug: independence-blue-cross-coverage-search-example
- key_count: 6
  name: Independence Blue Cross Explanation Of Benefit Search Example
  slug: independence-blue-cross-explanation-of-benefit-search-example
- key_count: 6
  name: Independence Blue Cross Medication Knowledge Search Example
  slug: independence-blue-cross-medication-knowledge-search-example
- key_count: 6
  name: Independence Blue Cross Organization Search Example
  slug: independence-blue-cross-organization-search-example
- key_count: 11
  name: Independence Blue Cross Patient Read Example
  slug: independence-blue-cross-patient-read-example
- key_count: 6
  name: Independence Blue Cross Practitioner Search Example
  slug: independence-blue-cross-practitioner-search-example
features:
- description: SMART on FHIR / OAuth 2.0 secured member access (Medicare Advantage and Keystone HMO CHIP populations) to AllergyIntolerance, CarePlan, Condition, Coverage, DiagnosticReport, Encounter, ExplanationOfBenefit, Goal, Immunization, Location, Medication, MedicationDispense, MedicationRequest, Observation, Organization, Patient, Practitioner, PractitionerRole, and Procedure FHIR R4 resources.
  name: HL7 FHIR R4 Patient Access API
- description: Public, unauthenticated Da Vinci PDex Plan-Net FHIR Provider Directory exposing Practitioner, PractitionerRole, Organization, OrganizationAffiliation, Location, HealthcareService, InsurancePlan, and Endpoint resources for the Independence Blue Cross network.
  name: HL7 FHIR R4 Provider Directory API
- description: Public Da Vinci USDF Drug Formulary surface exposing MedicationKnowledge and List resources for the Independence Blue Cross covered drug list.
  name: HL7 FHIR R4 Drug Formulary API
- description: SMART configuration advertises `client-public`, `sso-openid-connect`, `launch-standalone`, `client-confidential-symmetric`, `context-standalone-patient`, `permission-offline`, and `permission-patient` capabilities. Authorize at `member.ibx.com/patientaccesssvc/oauth2/v1/authorize`, exchange at `eapics.ibx.com/oauth2/v2/token`.
  name: SMART App Launch 1.0.0 OAuth 2.0 with PKCE
- description: Patient Access aligns with CARIN BB, CPCDS, US Core 3.1.1, and Da Vinci PDex. Provider Directory implements Da Vinci PDex Plan-Net. Drug Formulary implements Da Vinci USDF.
  name: CARIN Blue Button / Da Vinci / US Core Conformance
- description: devportal.ibx.com provides documentation, registration (`/cmssignin/`), sandbox services, and per-app credentials. App onboarding support is at AppOnboardingSupport@ibx.com.
  name: Developer Portal Self-Service
- description: Monthly published in-network rate, allowed amount, and prescription drug JSON files for Keystone Health Plan East, QCC Insurance Company, and Independence Assurance Co, Inc. at `www.ibx.com/cmstic/?brand={khpe|qcc|iac}`.
  name: Transparency In Coverage Machine-Readable Files
- description: Independence Blue Cross does not maintain a public api-evangelist-discoverable GitHub organization for its FHIR developer surface; SDKs, sample code, and documentation are distributed through the dev portal rather than open-source repositories.
  name: No Public GitHub Organization
finops:
- has_sources: true
  method: generated
  name: Independence Blue Cross Finops
  primary_unit: ''
  service_category: Healthcare Interoperability
  slug: independence-blue-cross-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/independence-blue-cross.png
integrations:
- description: Independence Blue Cross is a subsidiary of Independence Health Group, Inc., the 2013 holding company that also owns AmeriHealth (commercial) and majority-owns AmeriHealth Caritas (Medicaid managed care).
  name: Independence Health Group
- description: Majority-owned (61.3%) by Independence with Blue Cross Blue Shield of Michigan as a 38.7% co-owner; runs Medicaid managed care, CHIP, D-SNP, LTSS, and Marketplace plans across thirteen states plus DC.
  name: AmeriHealth Caritas
- description: Independence operates AmeriHealth Insurance Company of New Jersey, a commercial payer serving roughly 209,000 New Jersey members.
  name: AmeriHealth New Jersey
- description: National third-party administrator (TPA) serving self-funded health plans, carriers, and administrators with business process outsourcing.
  name: AmeriHealth Administrators
- description: Independence-affiliated value-based primary care enablement company supporting coordinated, proactive care for primary care physicians.
  name: Tandigm Health
- description: Independence Blue Cross is an independent licensee of the Blue Cross Blue Shield Association serving Bucks, Chester, Delaware, Montgomery, and Philadelphia counties in PA.
  name: Blue Cross Blue Shield Association
- description: APIs exist to satisfy the CMS-9115-F Interoperability and Patient Access final rule for Medicare Advantage and Children's Health Insurance Program (CHIP) populations.
  name: CMS Interoperability Framework
- description: All three APIs implement HL7 FHIR 4.0.1 with SMART App Launch 1.0.0 security, CARIN BB, Da Vinci PDex / Plan-Net, and Da Vinci USDF guidance.
  name: HL7 FHIR R4
- description: Standard SMART App Launch authorization code flow and PKCE flow back the Patient Access security model. SMART configuration is published at the well-known endpoint on eapics.ibx.com.
  name: SMART on FHIR / OAuth 2.0 / OIDC / PKCE
- description: Underwriting carriers include Keystone Health Plan East, QCC Insurance Company, Independence Assurance Co, Inc., and Keystone Health Plan East HMO products. Each publishes its own Transparency in Coverage machine-readable files.
  name: Carrier Brands
json_schemas:
- name: IBX Coverage (CARIN BB subset)
  property_count: 13
  slug: independence-blue-cross-coverage
- name: IBX ExplanationOfBenefit (CARIN BB subset)
  property_count: 16
  slug: independence-blue-cross-explanation-of-benefit
- name: IBX Location (Da Vinci Plan-Net subset)
  property_count: 13
  slug: independence-blue-cross-location
- name: IBX Organization (Da Vinci Plan-Net subset)
  property_count: 12
  slug: independence-blue-cross-organization
- name: IBX Patient (US Core 3.1.1 subset)
  property_count: 10
  slug: independence-blue-cross-patient
- name: IBX Practitioner (Da Vinci Plan-Net subset)
  property_count: 9
  slug: independence-blue-cross-practitioner
json_structures:
- name: Independence Blue Cross Health Plan Structure
  property_count: 7
  slug: independence-blue-cross-health-plan-structure
jsonld:
- class_count: 23
  name: Independence Blue Cross Context
  property_count: 12
  slug: independence-blue-cross-context
layout: provider
modified: '2026-08-15'
name: Independence Blue Cross
nav: Providers
network: true
overview: 'Independence Blue Cross publishes 4 API contracts indexed on the [APIs.io](https://apis.io/) network, including Formulary API, Patient Access API, Provider Directory API, and 1 more. Tagged areas include Healthcare, Health Insurance, Blue Cross Blue Shield, Managed Care, and Medicare.


  The Independence Blue Cross catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Independence Blue Cross'' developer surface includes sandbox, getting-started guide, support, code examples, authentication, developer portal, documentation, and 65 more developer resources.'
plans:
- name: Independence Blue Cross Plans Pricing
  plan_count: 5
  slug: independence-blue-cross-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 5
  name: Independence Blue Cross Rate Limits
  slug: independence-blue-cross-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Independence Blue Cross — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: independence-blue-cross-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 0
  extends: []
  name: Independence Blue Cross API Rules
  rule_count: 0
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 0
  slug: independence-blue-cross-rules
scopes:
- name: Independence Blue Cross Scopes
  scope_count: 4
  slug: independence-blue-cross-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: strong
  composite: 57.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.73
      facet: regulatory
      mean: 12.1
      score: 43.6
      weight: 0.15
    base: 52.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.46
  coverage:
    artifact_dirs: 45
    catalog_earned: 70.5
    catalog_earned_first_party: 0.0
    catalog_gap: 44.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 31.8
    contract_quality: 64.0
    developer_ergonomics: 56.4
    discoverability: 78.6
    operational_transparency: 14.3
  previous_composite: 57.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: carin-blue-button
    - jurisdiction: US
      standard: hipaa
    - jurisdiction: US
      standard: us-core
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 43.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/independence-blue-cross/independence-blue-cross-2026-06-20T183313.png
security:
- kind: authentication
  name: Independence Blue Cross Authentication
  slug: independence-blue-cross-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: Independence Blue Cross Domain Security
  slug: independence-blue-cross-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: independence-blue-cross-check-drug-coverage
  slug: independence-blue-cross-check-drug-coverage
  url: https://artifacts.apis.io/independence-blue-cross/skills/independence-blue-cross-check-drug-coverage.md
- name: independence-blue-cross-find-in-network-provider
  slug: independence-blue-cross-find-in-network-provider
  url: https://artifacts.apis.io/independence-blue-cross/skills/independence-blue-cross-find-in-network-provider.md
- name: independence-blue-cross-member-health-record-access
  slug: independence-blue-cross-member-health-record-access
  url: https://artifacts.apis.io/independence-blue-cross/skills/independence-blue-cross-member-health-record-access.md
slug: independence-blue-cross
solutions:
- description: Group commercial coverage for individuals, families, small and mid-sized businesses, large employers, municipalities, unions, and education boards in southeastern Pennsylvania.
  name: Commercial Health Plans
- description: Keystone 65 HMO, Personal Choice 65 PPO, and related Medicare Advantage products including PA and re-entered NJ MA markets in 2024. Patient Access FHIR API is required for this population under CMS-9115-F.
  name: Medicare Advantage
- description: Keystone HMO CHIP covers eligible children in southeastern Pennsylvania under the Pennsylvania CHIP program; CHIP members are in scope for the Patient Access API.
  name: Children's Health Insurance Program (CHIP)
- description: Medicaid managed care delivered through the AmeriHealth Caritas subsidiary family (Keystone First, AmeriHealth Caritas Pennsylvania, AmeriHealth Caritas DC, AmeriHealth Caritas Delaware, AmeriHealth Caritas Louisiana, AmeriHealth Caritas North Carolina, AmeriHealth Caritas New Hampshire, AmeriHealth Caritas Ohio, AmeriHealth Caritas Florida, First Choice by Select Health of South Carolina, and Blue Cross Complete of Michigan).
  name: Medicaid (Through AmeriHealth Caritas)
- description: IBX Dental coverage offered through Keystone and United Concordia networks for commercial, Medicare, and individual buyers.
  name: Dental
- description: Vision coverage and provider network delivered through partner vision networks for commercial and Medicare buyers.
  name: Vision
- description: Behavioral health benefits embedded in commercial, Medicare Advantage, and Medicaid lines; PerformCare (operated by AmeriHealth Caritas) supports PA behavioral health.
  name: Behavioral Health
- description: Pharmacy benefits administration including the covered drug list (formulary) surfaced via the Drug Formulary FHIR API.
  name: Pharmacy Benefits
tags:
- Healthcare
- Health Insurance
- Blue Cross Blue Shield
- Managed Care
- Medicare
- Medicare Advantage
- Medicaid
- CHIP
- Commercial
- Dental
- Vision
- Behavioral Health
- Pharmacy Benefits
- Interoperability
- FHIR
- SMART on FHIR
- CMS
- Patient Access
- Provider Directory
- Drug Formulary
- Transparency In Coverage
use_cases:
- description: Consumer health apps allow Independence Medicare Advantage and Keystone HMO CHIP members to consent to share their clinical, claims, encounter, medication, and immunization history with third-party personal health record (PHR) apps.
  name: Member Health Record Aggregation
- description: Member-facing tools, broker apps, and care navigation tools query the public Da Vinci Plan-Net Provider Directory FHIR API to find in-network Practitioners, PractitionerRoles, Organizations, and Locations across southeastern PA.
  name: Provider Directory Lookups
- description: Members, prescribers, and pharmacy apps query the public USDF Drug Formulary FHIR API to confirm whether a medication is covered, the tier, and any prior authorization requirements before filling.
  name: Drug Formulary Browsing
- description: When a member switches plans, the Patient Access surface can inform payer-to-payer exchange workflows aligned with Da Vinci PDex to migrate clinical history.
  name: Payer-To-Payer Data Sharing
- description: Researchers, employers, and consumer cost-transparency tools ingest the monthly Transparency in Coverage machine-readable files for Keystone Health Plan East, QCC, and IAC to compare in-network rates and allowed amounts.
  name: Price Comparison & Cost Transparency
- description: Population health partners ingest member-authorized FHIR data to support HEDIS measure capture, risk adjustment, care-gap closure, and SDOH reporting.
  name: Clinical & Quality Reporting
website: https://www.ibx.com
---
