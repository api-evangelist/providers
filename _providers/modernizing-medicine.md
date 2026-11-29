---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.2
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: ModMed Agentic Access
  operation_count: 125
  slug: modernizing-medicine-agentic-access
  summary_line: 125 operations · 20 acting
api_count: 4
apis:
- baseURL: https://stage.ema-api.com/ema-dev/firm/apiportal/ema
  baseurl_source: declared
  description: Appoitments and Slots Details
  name: ModMed Appointments and Slots API
  slug: modernizing-medicine-appointments-and-slots-api
- baseURL: https://sso.ema.md
  baseurl_source: contract
  description: SMART-on-FHIR OAuth 2.0 endpoints.
  name: ModMed Authentication API
  slug: modernizing-medicine-authentication-api
- baseURL: https://fhirmp.mmi.prod.fhir.ema-api.com/fhir/r4
  baseurl_source: contract
  conformant_ops: 0
  description: Capability Statement
  name: ModMed Capability Statement API
  slug: modernizing-medicine-capability-statement-api
- baseURL: https://fhirmp.mmi.prod.fhir.ema-api.com/fhir/r4
  baseurl_source: contract
  description: 'The CareTeam FHIR resource type<br/>Base profile: http://hl7.org/fhir/us/core/StructureDefinition/us-core-careteam'
  name: ModMed Care Team API
  slug: modernizing-medicine-careteam-api
- baseURL: https://stage.ema-api.com/ema-dev/firm/apiportal/ema
  baseurl_source: declared
  description: Charges/Financial details
  name: ModMed Charges/Financial API
  slug: modernizing-medicine-charges-financial-api
- baseURL: https://stage.ema-api.com/ema-dev/firm/apiportal/ema
  baseurl_source: declared
  description: Clinical Data/Clipboard details
  name: ModMed Clinical Data/Clipboard API
  slug: modernizing-medicine-clinical-data-clipboard-api
- baseURL: https://fhirmp.mmi.prod.fhir.ema-api.com/fhir/r4
  baseurl_source: contract
  description: 'The Condition FHIR resource type<br/>Base profile: http://hl7.org/fhir/us/core/StructureDefinition/us-core-condition'
  name: ModMed Condition API
  slug: modernizing-medicine-condition-api
- baseURL: https://fhirmp.mmi.prod.fhir.ema-api.com/fhir/r4
  baseurl_source: contract
  description: 'The Coverage FHIR resource type<br/>Base profile: http://hl7.org/fhir/us/core/StructureDefinition/us-core-coverage'
  name: ModMed Coverage API
  slug: modernizing-medicine-coverage-api
- baseURL: https://fhirmp.mmi.prod.fhir.ema-api.com/fhir/r4
  baseurl_source: contract
  description: 'The Device FHIR resource type<br/>Base profile: http://hl7.org/fhir/us/core/StructureDefinition/us-core-implantable-device'
  name: ModMed Device API
  slug: modernizing-medicine-device-api
- baseURL: https://fhirmp.mmi.prod.fhir.ema-api.com/fhir/r4
  baseurl_source: contract
  description: The DiagnosticReport FHIR resource type
  name: ModMed Diagnostic Report API
  slug: modernizing-medicine-diagnosticreport-api
- baseURL: https://stage.ema-api.com/ema-dev/firm/apiportal/ema
  baseurl_source: declared
  description: Documents details
  name: ModMed Documents API
  slug: modernizing-medicine-documents-api
- baseURL: https://fhirmp.mmi.prod.fhir.ema-api.com/fhir/r4
  baseurl_source: contract
  description: 'The Encounter FHIR resource type<br/>Base profile: http://hl7.org/fhir/us/core/StructureDefinition/us-core-encounter'
  name: ModMed Encounter API
  slug: modernizing-medicine-encounter-api
- baseURL: https://stage.ema-api.com/ema-dev/firm/apiportal/ema
  baseurl_source: declared
  description: Encounters/Visits details
  name: ModMed Encounters/Visits API
  slug: modernizing-medicine-encounters-visits-api
- baseURL: https://fhirmp.mmi.prod.fhir.ema-api.com/fhir/r4
  baseurl_source: contract
  conformant_ops: 0
  description: The Endpoint FHIR resource type
  name: ModMed Endpoint API
  slug: modernizing-medicine-endpoint-api
- baseURL: https://fhirmp.mmi.prod.fhir.ema-api.com/fhir/r4
  baseurl_source: contract
  description: 'The Goal FHIR resource type<br/>Base profile: http://hl7.org/fhir/us/core/StructureDefinition/us-core-goal'
  name: ModMed Goal API
  slug: modernizing-medicine-goal-api
- baseURL: https://fhirmp.mmi.prod.fhir.ema-api.com/fhir/r4
  baseurl_source: contract
  description: The Group FHIR resource type
  name: ModMed Group API
  slug: modernizing-medicine-group-api
- baseURL: https://fhirmp.mmi.prod.fhir.ema-api.com/fhir/r4
  baseurl_source: contract
  description: 'The Immunization FHIR resource type<br/>Base profile: http://hl7.org/fhir/us/core/StructureDefinition/us-core-immunization'
  name: ModMed Immunization API
  slug: modernizing-medicine-immunization-api
- baseURL: https://stage.ema-api.com/ema-dev/firm/apiportal/ema
  baseurl_source: declared
  description: Insurance Details
  name: ModMed Insurance API
  slug: modernizing-medicine-insurance-api
- baseURL: https://fhirmp.mmi.prod.fhir.ema-api.com/fhir/r4
  baseurl_source: contract
  description: 'The Location FHIR resource type<br/>Base profile: http://hl7.org/fhir/us/core/StructureDefinition/us-core-location'
  name: ModMed Location API
  slug: modernizing-medicine-location-api
- baseURL: https://stage.ema-api.com/ema-dev/firm/apiportal/ema
  baseurl_source: declared
  description: Locations/Facilities details
  name: ModMed Locations/Facilities API
  slug: modernizing-medicine-locations-facilities-api
- baseURL: https://fhirmp.mmi.prod.fhir.ema-api.com/fhir/r4
  baseurl_source: contract
  description: 'The Medication FHIR resource type<br/>Base profile: http://hl7.org/fhir/StructureDefinition/Medication'
  name: ModMed Medication API
  slug: modernizing-medicine-medication-api
- baseURL: https://fhirmp.mmi.prod.fhir.ema-api.com/fhir/r4
  baseurl_source: contract
  description: The MedicationDispense API from ModMed — 2 operation(s) for medicationdispense.
  name: ModMed Medication Dispense API
  slug: modernizing-medicine-medicationdispense-api
- baseURL: https://fhirmp.mmi.prod.fhir.ema-api.com/fhir/r4
  baseurl_source: contract
  description: The Observation FHIR resource type
  name: ModMed Observation API
  slug: modernizing-medicine-observation-api
- baseURL: https://fhirmp.mmi.prod.fhir.ema-api.com/fhir/r4
  baseurl_source: contract
  description: 'The OperationDefinition FHIR resource type<br/>Base profile: http://hl7.org/fhir/StructureDefinition/OperationDefinition'
  name: ModMed Operation Definition API
  slug: modernizing-medicine-operationdefinition-api
- baseURL: https://fhirmp.mmi.prod.fhir.ema-api.com/fhir/r4
  baseurl_source: contract
  description: 'The Organization FHIR resource type<br/>Base profile: http://hl7.org/fhir/us/core/StructureDefinition/us-core-organization'
  name: ModMed Organization API
  slug: modernizing-medicine-organization-api
- baseURL: https://fhirmp.mmi.prod.fhir.ema-api.com/fhir/r4
  baseurl_source: contract
  description: 'The Patient FHIR resource type<br/>Base profile: http://hl7.org/fhir/us/core/StructureDefinition/us-core-patient'
  name: ModMed Patient API
  slug: modernizing-medicine-patient-api
- baseURL: https://fhirmp.mmi.prod.fhir.ema-api.com/fhir/r4
  baseurl_source: contract
  description: 'The Practitioner FHIR resource type<br/>Base profile: http://hl7.org/fhir/us/core/StructureDefinition/us-core-practitioner'
  name: ModMed Practitioner API
  slug: modernizing-medicine-practitioner-api
- baseURL: https://fhirmp.mmi.prod.fhir.ema-api.com/fhir/r4
  baseurl_source: contract
  description: 'The Procedure FHIR resource type<br/>Base profile: http://hl7.org/fhir/us/core/StructureDefinition/us-core-procedure'
  name: ModMed Procedure API
  slug: modernizing-medicine-procedure-api
- baseURL: https://fhirmp.mmi.prod.fhir.ema-api.com/fhir/r4
  baseurl_source: contract
  description: 'The Provenance FHIR resource type<br/>Base profile: http://hl7.org/fhir/us/core/StructureDefinition/us-core-provenance'
  name: ModMed Provenance API
  slug: modernizing-medicine-provenance-api
- baseURL: https://stage.ema-api.com/ema-dev/firm/apiportal/ema
  baseurl_source: declared
  description: Providers details
  name: ModMed Providers and Referring Providers API
  slug: modernizing-medicine-providers-and-referring-providers-api
- baseURL: https://fhirmp.mmi.prod.fhir.ema-api.com/fhir/r4
  baseurl_source: contract
  description: The Questionnaire API from ModMed — 2 operation(s) for questionnaire.
  name: ModMed Questionnaire API
  slug: modernizing-medicine-questionnaire-api
- baseURL: https://fhirmp.mmi.prod.fhir.ema-api.com/fhir/r4
  baseurl_source: contract
  description: The QuestionnaireResponse API from ModMed — 2 operation(s) for questionnaireresponse.
  name: ModMed Questionnaire Response API
  slug: modernizing-medicine-questionnaireresponse-api
- baseURL: https://fhirmp.mmi.prod.fhir.ema-api.com/fhir/r4
  baseurl_source: contract
  description: The RelatedPerson API from ModMed — 2 operation(s) for relatedperson.
  name: ModMed Related Person API
  slug: modernizing-medicine-relatedperson-api
- baseURL: https://fhirmp.mmi.prod.fhir.ema-api.com/fhir/r4
  baseurl_source: contract
  description: 'The ServiceRequest FHIR resource type<br/>Base profile: http://hl7.org/fhir/us/core/StructureDefinition/us-core-servicerequest'
  name: ModMed Service Request API
  slug: modernizing-medicine-servicerequest-api
- baseURL: https://fhirmp.mmi.prod.fhir.ema-api.com/fhir/r4
  baseurl_source: contract
  description: The Specimen API from ModMed — 2 operation(s) for specimen.
  name: ModMed Specimen API
  slug: modernizing-medicine-specimen-api
- baseURL: https://stage.ema-api.com/ema-dev/firm/apiportal/ema
  baseurl_source: declared
  description: Tasks/Recalls Details
  name: ModMed Tasks/Recalls API
  slug: modernizing-medicine-tasks-recalls-api
- baseURL: https://stage.ema-api.com/ema-dev/firm/apiportal/ema
  baseurl_source: declared
  description: Transcription details
  name: ModMed Transcription API
  slug: modernizing-medicine-transcription-api
- baseURL: https://fhirmp.mmi.prod.fhir.ema-api.com/fhir/r4
  baseurl_source: contract
  description: The ValueSet FHIR resource type
  name: ModMed Value Set API
  slug: modernizing-medicine-valueset-api
- baseURL: https://fhirmp.mmi.prod.fhir.ema-api.com/fhir/r4
  baseurl_source: contract
  description: 'The AllergyIntolerance FHIR resource type Base profile: http://hl7.org/fhir/us/core/StructureDefinition/us-core-allergyintolerance'
  name: ModMed Allergy Intolerance API
  slug: modernizing-medicine-allergy-intolerance-api
- baseURL: https://fhirmp.mmi.prod.fhir.ema-api.com/fhir/r4
  baseurl_source: contract
  description: 'The CarePlan FHIR resource type Base profile: http://hl7.org/fhir/us/core/StructureDefinition/us-core-careplan'
  name: ModMed Care plan API
  slug: modernizing-medicine-care-plan-api
- baseURL: https://fhirmp.mmi.prod.fhir.ema-api.com/fhir/r4
  baseurl_source: contract
  description: 'The DocumentReference FHIR resource type Base profile: http://hl7.org/fhir/us/core/StructureDefinition/us-core-documentreference'
  name: ModMed Document Reference API
  slug: modernizing-medicine-document-reference-api
- baseURL: https://fhirmp.mmi.prod.fhir.ema-api.com/fhir/r4
  baseurl_source: contract
  description: 'The MedicationRequest FHIR resource type Base profile: http://hl7.org/fhir/us/core/StructureDefinition/us-core-medicationrequest'
  name: ModMed Medication Request API
  slug: modernizing-medicine-medication-request-api
- baseURL: https://fhirmp.mmi.prod.fhir.ema-api.com/fhir/r4
  baseurl_source: contract
  description: 'The PractitionerRole FHIR resource type Base profile: http://hl7.org/fhir/us/core/StructureDefinition/us-core-practitionerrole'
  name: ModMed Practitioner Role API
  slug: modernizing-medicine-practitioner-role-api
artifact_total: 99
collections:
- collection_type: open
  name: ModMed Certified Allergy Intolerance API
  slug: open-modernizing-medicine-allergyintolerance-api
- collection_type: open
  name: EMA Proprietary Appointments and Slots API
  slug: open-modernizing-medicine-appointments-and-slots-api
- collection_type: open
  name: Modernizing Medicine Authentication API
  slug: open-modernizing-medicine-authentication-api
- collection_type: open
  name: Modernizing Medicine Capability Statement API
  slug: open-modernizing-medicine-capability-statement-api
- collection_type: open
  name: ModMed Certified Care Plan API
  slug: open-modernizing-medicine-careplan-api
- collection_type: open
  name: ModMed Certified Care Team API
  slug: open-modernizing-medicine-careteam-api
- collection_type: open
  name: EMA Proprietary Charges/Financial API
  slug: open-modernizing-medicine-charges-financial-api
- collection_type: open
  name: EMA Proprietary Clinical Data/Clipboard API
  slug: open-modernizing-medicine-clinical-data-clipboard-api
- collection_type: open
  name: ModMed Certified Condition API
  slug: open-modernizing-medicine-condition-api
- collection_type: open
  name: ModMed Certified Coverage API
  slug: open-modernizing-medicine-coverage-api
- collection_type: open
  name: ModMed Certified Device API
  slug: open-modernizing-medicine-device-api
- collection_type: open
  name: ModMed Certified Diagnostic Report API
  slug: open-modernizing-medicine-diagnosticreport-api
- collection_type: open
  name: ModMed Certified Document Reference API
  slug: open-modernizing-medicine-documentreference-api
- collection_type: open
  name: EMA Proprietary Documents API
  slug: open-modernizing-medicine-documents-api
- collection_type: open
  name: ModMed Certified Encounter API
  slug: open-modernizing-medicine-encounter-api
- collection_type: open
  name: EMA Proprietary Encounters/Visits API
  slug: open-modernizing-medicine-encounters-visits-api
- collection_type: open
  name: ModMed Certified Endpoint API
  slug: open-modernizing-medicine-endpoint-api
- collection_type: open
  name: ModMed Certified Goal API
  slug: open-modernizing-medicine-goal-api
- collection_type: open
  name: ModMed Certified Group API
  slug: open-modernizing-medicine-group-api
- collection_type: open
  name: ModMed Certified Immunization API
  slug: open-modernizing-medicine-immunization-api
- collection_type: open
  name: EMA Proprietary Insurance API
  slug: open-modernizing-medicine-insurance-api
- collection_type: open
  name: ModMed Certified Location API
  slug: open-modernizing-medicine-location-api
- collection_type: open
  name: EMA Proprietary Locations/Facilities API
  slug: open-modernizing-medicine-locations-facilities-api
- collection_type: open
  name: ModMed Certified Medication API
  slug: open-modernizing-medicine-medication-api
- collection_type: open
  name: ModMed Certified Medication Dispense API
  slug: open-modernizing-medicine-medicationdispense-api
- collection_type: open
  name: ModMed Certified Medication Request API
  slug: open-modernizing-medicine-medicationrequest-api
- collection_type: open
  name: ModMed Certified Observation API
  slug: open-modernizing-medicine-observation-api
- collection_type: open
  name: ModMed Certified Operation Definition API
  slug: open-modernizing-medicine-operationdefinition-api
- collection_type: open
  name: ModMed Certified Organization API
  slug: open-modernizing-medicine-organization-api
- collection_type: open
  name: Modernizing Medicine Patient API
  slug: open-modernizing-medicine-patient-api
- collection_type: open
  name: ModMed Certified Practitioner API
  slug: open-modernizing-medicine-practitioner-api
- collection_type: open
  name: ModMed Certified Practitioner Role API
  slug: open-modernizing-medicine-practitionerrole-api
- collection_type: open
  name: ModMed Certified Procedure API
  slug: open-modernizing-medicine-procedure-api
- collection_type: open
  name: ModMed Certified Provenance API
  slug: open-modernizing-medicine-provenance-api
- collection_type: open
  name: EMA Proprietary Providers and Referring Providers API
  slug: open-modernizing-medicine-providers-and-referring-providers-api
- collection_type: open
  name: ModMed Certified Questionnaire API
  slug: open-modernizing-medicine-questionnaire-api
- collection_type: open
  name: ModMed Certified Questionnaire Response API
  slug: open-modernizing-medicine-questionnaireresponse-api
- collection_type: open
  name: ModMed Certified Related Person API
  slug: open-modernizing-medicine-relatedperson-api
- collection_type: open
  name: ModMed Certified Service Request API
  slug: open-modernizing-medicine-servicerequest-api
- collection_type: open
  name: ModMed Certified Specimen API
  slug: open-modernizing-medicine-specimen-api
- collection_type: open
  name: EMA Proprietary Tasks/Recalls API
  slug: open-modernizing-medicine-tasks-recalls-api
- collection_type: open
  name: EMA Proprietary Transcription API
  slug: open-modernizing-medicine-transcription-api
- collection_type: open
  name: ModMed Certified Value Set API
  slug: open-modernizing-medicine-valueset-api
common:
- group: other
  href: https://artifacts.apis.io/modernizing-medicine/capabilities/modernizing-medicine-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/modernizing-medicine-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.modmed.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.api.modmed.com/
- group: docs
  title: ''
  type: Documentation
  url: https://portal.api.modmed.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://portal.api.modmed.com/reference/getting-started-2
- group: start
  title: ''
  type: GettingStarted
  url: https://portal.api.modmed.com/docs/getting-started
- group: start
  title: ''
  type: SignUp
  url: https://www.modmed.com/synapsys/developers/
- group: operate
  title: ''
  type: Support
  url: https://www.modmed.com/support/
- group: company
  title: ''
  type: Blog
  url: https://www.modmed.com/resources/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.modmed.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.modmed.com/privacy-policy/
- group: other
  title: ''
  type: Marketplace
  url: https://modmed.my.site.com/synapsysmarketplace/s/
- group: auth
  href: https://artifacts.apis.io/modernizing-medicine/authentication/modernizing-medicine-authentication.yml
  title: ''
  type: Authentication
  url: authentication/modernizing-medicine-authentication.yml
- group: auth
  href: https://artifacts.apis.io/modernizing-medicine/scopes/modernizing-medicine-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/modernizing-medicine-scopes.yml
- group: design
  href: https://artifacts.apis.io/modernizing-medicine/conventions/modernizing-medicine-conventions.yml
  title: ''
  type: Conventions
  url: conventions/modernizing-medicine-conventions.yml
- group: operate
  href: https://artifacts.apis.io/modernizing-medicine/rate-limits/modernizing-medicine-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/modernizing-medicine-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/modernizing-medicine/errors/modernizing-medicine-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/modernizing-medicine-problem-types.yml
- group: design
  href: https://artifacts.apis.io/modernizing-medicine/lifecycle/modernizing-medicine-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/modernizing-medicine-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://portal.api.modmed.com/reference/authentication-1
- group: design
  href: https://artifacts.apis.io/modernizing-medicine/conformance/modernizing-medicine-conformance.yml
  title: ''
  type: Conformance
  url: conformance/modernizing-medicine-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.modmed.com/onc-certification/
- group: design
  href: https://artifacts.apis.io/modernizing-medicine/data-model/modernizing-medicine-data-model.yml
  title: ''
  type: DataModel
  url: data-model/modernizing-medicine-data-model.yml
- group: start
  href: https://artifacts.apis.io/modernizing-medicine/sandbox/modernizing-medicine-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/modernizing-medicine-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/modernizing-medicine/well-known/modernizing-medicine-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/modernizing-medicine-well-known.yml
- group: auth
  href: https://artifacts.apis.io/modernizing-medicine/well-known/modernizing-medicine-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/modernizing-medicine-security.txt
- group: other
  title: ''
  type: APICatalog
  url: https://mm-fhir-endpoint-display.prod.fhir.ema-api.com/
- group: auth
  title: ''
  type: Security
  url: https://www.modmed.com/security/
- group: auth
  href: https://artifacts.apis.io/modernizing-medicine/security/modernizing-medicine-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/modernizing-medicine-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/modernizing-medicine/security/modernizing-medicine-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/modernizing-medicine-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/modernizing-medicine/agentic-access/modernizing-medicine-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/modernizing-medicine-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/modernizing-medicine/mcp/modernizing-medicine-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/modernizing-medicine-mcp.yml
- group: build
  href: https://artifacts.apis.io/modernizing-medicine/mcp/modernizing-medicine-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/modernizing-medicine-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/modernizing-medicine/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/modernizing-medicine/llms/modernizing-medicine-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/modernizing-medicine-llms.txt
- group: other
  href: https://artifacts.apis.io/modernizing-medicine/overlays/modernizing-medicine-ema-proprietary-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/modernizing-medicine-ema-proprietary-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/modernizing-medicine/overlays/modernizing-medicine-certified-fhir-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/modernizing-medicine-certified-fhir-api-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/modernizing-medicine/terms/modernizing-medicine-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/modernizing-medicine-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/modernizing-medicine/privacy/modernizing-medicine-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/modernizing-medicine-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/modernizing-medicine/compliance/modernizing-medicine-compliance.yml
  title: ''
  type: Attestations
  url: compliance/modernizing-medicine-compliance.yml
- group: other
  href: https://artifacts.apis.io/modernizing-medicine/eligibility/modernizing-medicine-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/modernizing-medicine-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/modernizing-medicine/ai-preferences/modernizing-medicine-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/modernizing-medicine-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/modernizing-medicine/data-license/modernizing-medicine-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/modernizing-medicine-data-license.yml
created: '2026-08-04'
description: 'ModMed (Modernizing Medicine, Inc., Boca Raton FL) builds specialty-specific cloud healthcare software — the EMA electronic health record, ModMed Practice Management, gGastro for gastroenterology, analytics, revenue cycle management and telehealth — for allergy, dermatology, ENT, gastroenterology, OBGYN, ophthalmology, orthopedics, pain management, plastic surgery, podiatry and urology practices. It publishes two public APIs from one developer portal at portal.api.modmed.com: the EMA Proprietary API, a FHIR R4-style read/write interface under /fhir/v2 covering patients, appointments, slots, coverage, charges, documents and clinical data for synapSYS Marketplace vendors; and the ModMed Certified FHIR API, an ONC-certified HL7 FHIR R4 / US Core read-and-search interface with SMART on FHIR app launch and Bulk FHIR NDJSON export across EMA, ModMed PM, ModMed GI and gGastro. Customer FHIR service base URLs are published publicly as required by the 21st Century Cures Act.'
image: https://www.modmed.com/wp-content/uploads/2024/12/cropped-mm-favicon_512-270x270.png
layout: provider
mcp_servers:
- description: ModMed serves an MCP endpoint on its API portal host as part of the ReadMe documentation platform. It is a DOCUMENTATION-plane server — its tools search the ModMed API docs and can proxy requests to t
  name: ModMed MCP Server
  slug: modmed-api-portal-docs
modified: '2026-08-04'
name: ModMed
nav: Providers
network: true
overview: 'ModMed publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 43 APIs, including Appointments and Slots API, Authentication API, Capability Statement API, and 40 more. Tagged areas include Company, Healthcare, Electronic Health Records, Practice Management, and FHIR.


  The ModMed catalog on APIs.io includes 1 Spectral governance ruleset.


  ModMed''s developer surface includes documentation, API reference, getting-started guide, signup flow, support, engineering blog, authentication, and 35 more developer resources.'
random_paper: 11
rate_limits:
- limit_count: 2
  name: ModMed Rate Limits
  slug: modernizing-medicine-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: ModMed API Rules
  rule_count: 63
  severity_counts:
    error: 48
    hint: 0
    info: 2
    warn: 13
  slug: modernizing-medicine-rules
scopes:
- name: ModMed Scopes
  scope_count: 76
  slug: modernizing-medicine-scopes
  summary_line: 76 scopes · authorizationCode
score:
  band: strong
  composite: 61.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 7.56
      facet: regulatory
      mean: 12.1
      score: 62.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.87
  coverage:
    artifact_dirs: 35
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 31.8
    contract_quality: 54.8
    developer_ergonomics: 66.1
    discoverability: 90.0
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 43
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: us-core
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 62.5
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/modernizing-medicine/modernizing-medicine-2026-08-07T184015.png
security:
- kind: authentication
  name: ModMed Authentication
  slug: modernizing-medicine-authentication
  summary_line: apiKey/http/oauth2/openIdConnect · 3 schemes
- kind: domain-security
  name: ModMed Domain Security
  slug: modernizing-medicine-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ModMed Vulnerability Disclosure
  slug: modernizing-medicine-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: Run a ModMed Bulk FHIR export
  slug: modernizing-medicine-bulk-fhir-export
- name: Schedule a ModMed appointment
  slug: modernizing-medicine-schedule-appointment
- name: Launch a SMART on FHIR app against ModMed
  slug: modernizing-medicine-smart-app-launch
- name: Submit charges into ModMed Practice Management
  slug: modernizing-medicine-submit-charges
- name: Sync a ModMed patient and their insurance coverage
  slug: modernizing-medicine-sync-patient-and-coverage
slug: modernizing-medicine
tags:
- Company
- Healthcare
- Electronic Health Records
- Practice Management
- FHIR
- Health IT
- Interoperability
- Medical Billing
- SMART on FHIR
- Telehealth
website: https://www.modmed.com/
---
