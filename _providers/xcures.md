---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 58.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://partner.xcures.com
  baseurl_source: declared
  description: Account creation (e.g., identity proofing, eConsent) that is required for a patient to progress on the xCures Platform.
  name: xCures Application API
  phrasing_intents:
  - id: PublicApplicationController_get
    intent: Get a patient registry application
    question: How do I look up an application in the patient registry?
  - id: PublicApplicationController_create
    intent: Create a registry application
    question: How do I add a new patient to the registry?
  - id: PublicApplicationController_resendVerification
    intent: Resend an application invite
    question: How do I resend the consent email to an applicant?
  phrasing_ops: 3
  slug: xcures-application-api
- baseURL: https://partner.xcures.com
  baseurl_source: declared
  description: AI-powered feature leveraging xCures’ targeted data extraction/processing to populate validated, customizable question/answer-style items. Responses can be highly flexible and every item returns a jus
  name: xCures Checklist API
  phrasing_intents:
  - id: PublicChecklistController_list
    intent: List checklists for a project
    question: Which checklists are configured for my project?
  - id: PublicChecklistController_evaluate
    intent: Evaluate a checklist for a subject
    question: How do I score a patient's checklist?
  - id: PublicChecklistController_submitItemFeedback
    intent: Submit feedback on a checklist item
    question: How do I flag a checklist item as harmful for a subject?
  phrasing_ops: 3
  slug: xcures-checklist-api
- baseURL: https://partner.xcures.com
  baseurl_source: declared
  description: Clinical concepts is a proprietary xCures higher-level, flattened, filtered, opinionated view of medical record information, structured around FHIR guidelines.
  name: xCures Clinical Concepts API
  phrasing_intents:
  - id: PublicClinicalConceptsController_searchConditions
    intent: Search a subject's conditions
    question: What conditions has a patient been diagnosed with?
  - id: PublicClinicalConceptsController_getCondition
    intent: Get one condition for a subject
    question: How do I look up a single condition by its ID?
  - id: PublicClinicalConceptsController_searchMedications
    intent: Search a subject's medications
    question: Which medications is a patient on?
  - id: PublicClinicalConceptsController_getMedication
    intent: Get one medication for a subject
    question: How do I look up a single medication by its ID?
  - id: PublicClinicalConceptsController_searchAllergies
    intent: Search a subject's allergies
    question: What allergies does a patient have?
  - id: PublicClinicalConceptsController_getAllergy
    intent: Get one allergy for a subject
    question: How do I look up a single allergy by its ID?
  - id: PublicClinicalConceptsController_searchProcedures
    intent: Search a subject's procedures
    question: What procedures has a patient had?
  - id: PublicClinicalConceptsController_getProcedure
    intent: Get one procedure for a subject
    question: How do I look up a single procedure by its ID?
  phrasing_ops: 30
  slug: xcures-clinical-concepts-api
- baseURL: https://partner.xcures.com
  baseurl_source: declared
  description: Patient records retrieved by the xCures platform and/or loaded by platform users.
  name: xCures Document API
  phrasing_intents:
  - id: PublicDocumentController_create
    intent: Create a document and get an upload URL
    question: How do I upload a new document for a patient?
  - id: PublicDocumentController_getAll
    intent: List a subject's documents
    question: Which documents exist for a patient subject?
  - id: PublicDocumentController_getById
    intent: Get a document
    question: What are the details of a specific document?
  - id: PublicDocumentController_update
    intent: Update a document
    question: Can I change the name or date on an existing document?
  - id: PublicDocumentController_reciprocity
    intent: Publish a document to the EHR network
    question: How do I publish a document for reciprocity with the EHR network?
  - id: PublicDocumentController_unpublish
    intent: Unpublish a document from reciprocity
    question: How do I stop a document from being shared with the EHR network?
  - id: PublicDocumentController_getPdfById
    intent: Get a PDF download URL for a document
    question: Can I download a PDF of a document?
  phrasing_ops: 7
  slug: xcures-document-api
- baseURL: https://partner.xcures.com
  baseurl_source: declared
  description: '**F**ast **H**ealthcare **I**nteroperability **R**esource is an international data model specification developed by HL7 International to enable healthcare data exchange and interoperability between di'
  name: xCures FHIR API
  phrasing_intents:
  - id: PublicFhirController_allergyIntolerance
    intent: List a patient's allergies
    question: What allergies does a patient have?
  - id: PublicFhirController_basic
    intent: List a patient's basic FHIR resources
    question: What basic FHIR resources exist for a patient?
  - id: PublicFhirController_carePlan
    intent: List a patient's care plans
    question: What care plans exist for a patient?
  - id: PublicFhirController_coverage
    intent: List a patient's insurance coverages
    question: What insurance coverages does a patient have?
  - id: PublicFhirController_condition
    intent: List a patient's conditions
    question: What conditions are recorded for a patient?
  - id: PublicFhirController_diagnosticReport
    intent: List a patient's diagnostic reports
    question: What diagnostic reports exist for a patient?
  - id: PublicFhirController_encounter
    intent: List a patient's encounters
    question: What encounters has a patient had?
  - id: PublicFhirController_medicationstatement
    intent: List a patient's medication statements
    question: What medications is a patient on?
  phrasing_ops: 13
  slug: xcures-fhir-api
- baseURL: https://partner.xcures.com
  baseurl_source: declared
  description: A configured workspace on the xCures Platform. Use this endpoint to discover the projectId value(s) required by other API calls, without needing to log into the portal.
  name: xCures Project API
  phrasing_intents:
  - id: PublicProjectController_getAll
    intent: List projects I can access
    question: Which projects can I see in the patient registry?
  phrasing_ops: 1
  slug: xcures-project-api
- baseURL: https://partner.xcures.com
  baseurl_source: declared
  description: A specified, approved request for patient records across the network (e.g., via Carequality/TEFCA to support treatment activities, via TEFCA for IAS queries) with an associated status (e.g., “complete
  name: xCures Query API
  phrasing_intents:
  - id: PublicQueryController_search
    intent: Search queries in the patient registry
    question: Which queries have been run on a subject in the patient registry?
  - id: PublicQueryController_create
    intent: Create a query for a subject
    question: How do I start a new query for a patient?
  - id: PublicQueryController_get
    intent: Get a query by ID
    question: What are the details of a specific query?
  phrasing_ops: 3
  slug: xcures-query-api
- baseURL: https://partner.xcures.com
  baseurl_source: declared
  description: Reciprocity or "Responder" workflows refer to the process of sharing clinical documentation housed within your system with other organizations/providers, when participating in health data exchange net
  name: xCures Reciprocity Template API
  phrasing_intents:
  - id: PublicReciprocityTemplateController_list
    intent: List reciprocity document templates
    question: Which reciprocity document templates are available for my project?
  phrasing_ops: 1
  slug: xcures-reciprocity-template-api
- baseURL: https://partner.xcures.com
  baseurl_source: declared
  description: An individual patient created on the xCures Platform.
  name: xCures Subject API
  phrasing_intents:
  - id: PublicSubjectController_search
    intent: Search subjects in the patient registry
    question: How do I find a patient by birth date or postal code?
  - id: PublicSubjectController_create
    intent: Create subjects in the patient registry
    question: How do I add patients to an Xcures registry?
  - id: PublicSubjectController_get
    intent: Get a subject by ID
    question: How do I look up one subject's details by its ID?
  - id: PublicSubjectController_update
    intent: Update a subject's details
    question: How do I change a patient's email or phone number?
  - id: PublicSubjectController_getClinicalConceptsStatus
    intent: Check clinical concept availability for a subject
    question: Are the clinical concepts available for a subject?
  - id: PublicSubjectControllerV2_create
    intent: Create a subject (v2)
    question: How do I create a subject and return it in the same request?
  phrasing_ops: 6
  slug: xcures-subject-api
- baseURL: https://partner.xcures.com
  baseurl_source: declared
  description: The AI-generated summary of a patient’s overall records and condition(s).
  name: xCures Summary API
  phrasing_intents:
  - id: PublicSummaryController_subjectSummary
    intent: Get a subject's summary
    question: Can I fetch a subject's summary for a project?
  phrasing_ops: 1
  slug: xcures-summary-api
- baseURL: https://partner.xcures.com
  baseurl_source: declared
  description: All API requests to xCures must provide an access token, retrieved via the standard OAuth authorization flow below.
  name: xCures O Auth API
  phrasing_intents:
  - id: PublicOAuthController_token
    intent: Get an access token
    question: How do I get a bearer token to call the xCures API?
  phrasing_ops: 1
  slug: xcures-oauth-api
artifact_total: 27
asyncapis:
- description: ''
  name: Xcures Application Webhooks
  slug: xcures-application-webhooks
common:
- group: other
  href: https://artifacts.apis.io/xcures/capabilities/xcures-capability-edges.yml
  title: xCures Business Capability Map
  type: CapabilityMap
  url: capabilities/xcures-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/xcures/overlays/xcures-patient-registry-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/xcures-patient-registry-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://xcures.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.xcures.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.xcures.com/api-introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.xcures.com/apis/current
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.xcures.com/api-introduction
- group: operate
  title: ''
  type: Support
  url: https://docs.xcures.com/support
- group: company
  title: ''
  type: Blog
  url: https://xcures.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/xCures
- group: start
  title: ''
  type: SignUp
  url: https://xcures.com/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://xcures.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://xcures.com/privacy-security-notice/
- group: auth
  title: ''
  type: TrustCenter
  url: https://xcures.com/trust/
- group: auth
  title: ''
  type: Compliance
  url: https://xcures.com/trust/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.xcures.com/
- group: build
  title: ''
  type: Postman
  url: https://docs.xcures.com/downloads/xCures_SDK_Workflows.postman_collection.json
- group: agent
  href: https://artifacts.apis.io/xcures/llms/xcures-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xcures-llms.txt
- group: other
  href: https://artifacts.apis.io/xcures/a2a/xcures-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/xcures-a2a.yml
- group: agent
  href: https://artifacts.apis.io/xcures/mcp/xcures-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/xcures-mcp.yml
- group: build
  href: https://artifacts.apis.io/xcures/mcp/xcures-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/xcures-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/xcures/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/xcures/well-known/xcures-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/xcures-well-known.yml
- group: design
  href: https://artifacts.apis.io/xcures/conventions/xcures-conventions.yml
  title: ''
  type: Conventions
  url: conventions/xcures-conventions.yml
- group: design
  href: https://artifacts.apis.io/xcures/conformance/xcures-conformance.yml
  title: ''
  type: Conformance
  url: conformance/xcures-conformance.yml
- group: design
  href: https://artifacts.apis.io/xcures/lifecycle/xcures-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/xcures-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/xcures/changelog/xcures-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/xcures-changelog.yml
- group: auth
  href: https://artifacts.apis.io/xcures/authentication/xcures-authentication.yml
  title: ''
  type: Authentication
  url: authentication/xcures-authentication.yml
- group: auth
  href: https://artifacts.apis.io/xcures/security/xcures-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xcures-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/xcures/plans/xcures-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/xcures-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/xcures/rate-limits/xcures-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/xcures-rate-limits.yml
- group: start
  href: https://artifacts.apis.io/xcures/sandbox/xcures-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/xcures-sandbox.yml
- group: build
  href: https://artifacts.apis.io/xcures/packages/xcures-packages.yml
  title: ''
  type: Packages
  url: packages/xcures-packages.yml
- group: design
  href: https://artifacts.apis.io/xcures/errors/xcures-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/xcures-problem-types.yml
- group: design
  href: https://artifacts.apis.io/xcures/data-model/xcures-data-model.yml
  title: ''
  type: DataModel
  url: data-model/xcures-data-model.yml
- group: design
  href: https://artifacts.apis.io/xcures/asyncapi/xcures-application-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/xcures-application-webhooks.yml
- group: design
  href: https://artifacts.apis.io/xcures/conventions/xcures-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/xcures-conventions.yml
- group: operate
  href: https://artifacts.apis.io/xcures/lifecycle/xcures-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/xcures-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/xcures/examples/_index.yml
  title: ''
  type: Examples
  url: examples/_index.yml
- group: operate
  title: ''
  type: Contact
  url: mailto:help@xcures.com
- group: other
  href: https://artifacts.apis.io/xcures/compliance/xcures-compliance.yml
  title: ''
  type: Attestations
  url: compliance/xcures-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/xcures/terms/xcures-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/xcures-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/xcures/privacy/xcures-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/xcures-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/xcures/eligibility/xcures-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/xcures-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/xcures/data-license/xcures-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/xcures-data-license.yml
created: '2026-09-04'
description: xCures operates the Clinical Clarity Engine, an AI platform that retrieves, organizes and structures fragmented patient medical records into decision-ready clinical data. Founded in 2018 and headquartered in Oakland, California, the company connects to national health information networks (Carequality and TEFCA) to pull a patient's longitudinal record across every provider and care location, then applies LLM-based named-entity/relation extraction and retrieval-augmented checklist assertion to normalize it into FHIR R4 resources, OHDSI/OMOP-mapped vocabularies (SNOMED, LOINC, RxNorm) and HL7 mCODE oncology elements, with every field anchored to its source document. The xCures Public API exposes that engine over REST at partner.xcures.com — patient (Subject) registration, network Query dispatch and polling, document retrieval and reciprocity publishing, FHIR resource reads and bulk export, fifteen Clinical Concepts domains, AI Checklist evaluation and subject summaries — authenticated
  with OAuth 2.0 client-credentials bearer tokens scoped by a ProjectId header. Originally an oncology real-world-data platform, it expanded to all therapeutic areas and is sold as SaaS, embedded API connections and de-identified real-world datasets to providers, diagnostics companies, value-based-care organizations and channel partners.
examples:
- key_count: 3
  name: xCures Workflow Playbook.Postman_Collection
  slug: xcures-workflow-playbook.postman_collection
finops:
- has_sources: true
  method: derived
  name: xCures Finops
  primary_unit: ''
  service_category: ''
  slug: xcures-finops
  template: true
image: https://xcures.com/wp-content/uploads/2026/06/default-image-sharing.png
layout: provider
mcp_servers:
- description: A remote MCP server xCures runs on its own documentation host as part of the Redocly Realm API Hub. It exposes the documentation corpus and the six published Agent Skills as MCP tools. It is a documen
  name: xCures Docs MCP Server
  slug: xcures-docs-mcp-server
modified: '2026-09-04'
name: xCures
nav: Providers
network: true
overview: 'xCures publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Application API, Checklist API, Clinical Concepts API, and 8 more. Tagged areas include Health, Healthcare, Medical Records, Interoperability, and FHIR.


  The xCures catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  xCures'' developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, changelog, and 38 more developer resources.'
plans:
- name: xCures Plans Pricing
  plan_count: 0
  slug: xcures-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 1
  name: xCures Rate Limits
  slug: xcures-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: xCures API Rules
  rule_count: 59
  severity_counts:
    error: 47
    hint: 0
    info: 4
    warn: 8
  slug: xcures-rules
score:
  band: strong
  composite: 63.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.67
      facet: regulatory
      mean: 12.1
      score: 29.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.31
  coverage:
    artifact_dirs: 40
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 31.8
    contract_quality: 60.0
    developer_ergonomics: 74.4
    discoverability: 75.0
    operational_transparency: 66.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 63.3
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    - jurisdiction: US
      standard: hitrust
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 29.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/xcures/xcures-2026-10-11T195246.png
security:
- kind: authentication
  name: xCures Authentication
  slug: xcures-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: xCures Domain Security
  slug: xcures-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: xCures Trust Center
  slug: xcures-trust-center
  summary_line: trust center published
skill_count: 6
skills:
- name: bulk-patient-onboarding
  slug: xcures-bulk-patient-onboarding
  url: https://artifacts.apis.io/xcures/skills/xcures-bulk-patient-onboarding.md
- name: byod-ingestion
  slug: xcures-byod-ingestion
  url: https://artifacts.apis.io/xcures/skills/xcures-byod-ingestion.md
- name: reciprocity
  slug: xcures-reciprocity
  url: https://artifacts.apis.io/xcures/skills/xcures-reciprocity.md
- name: requery-patient
  slug: xcures-requery-patient
  url: https://artifacts.apis.io/xcures/skills/xcures-requery-patient.md
- name: retrieval-only
  slug: xcures-retrieval-only
  url: https://artifacts.apis.io/xcures/skills/xcures-retrieval-only.md
- name: standard-treatment-workflow
  slug: xcures-standard-treatment-workflow
  url: https://artifacts.apis.io/xcures/skills/xcures-standard-treatment-workflow.md
slug: xcures
tags:
- Health
- Healthcare
- Medical Records
- Interoperability
- FHIR
- Oncology
- Real-World Data
- Clinical Data
- Artificial Intelligence
- TEFCA
- Carequality
- Patient Data
- HITRUST
- HIPAA
- A2A
website: https://xcures.com/
---
