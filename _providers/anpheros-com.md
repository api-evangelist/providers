---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 57
  human_in_the_loop: 8
  name: anpheros-com Agentic Access
  operation_count: 148
  slug: anpheros-com-agentic-access
  summary_line: 148 operations · 57 acting · 8 human-in-the-loop
api_count: 1
apis:
- baseURL: https://platform.anpheros.com
  baseurl_source: declared
  description: The Access requests API from anpheros-com — 1 operation(s) for access requests.
  name: anpheros-com Access requests API
  phrasing_intents:
  - id: bc_authorize_oauth_bc_authorize_post
    intent: Ask a patient to grant access to their records
    question: How do I ask a patient to share their records with my app?
  phrasing_ops: 1
  slug: anpheros-com-access-requests-api
- baseURL: https://platform.anpheros.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Admin API from anpheros-com — 28 operation(s) for admin.
  name: anpheros-com Admin API
  phrasing_intents:
  - id: create_organization_admin_organizations_post
    intent: Create an organization
    question: How do I set up a new organization for my app?
  - id: list_organizations_admin_organizations_get
    intent: List organizations I belong to
    question: Which organizations does my API key have access to?
  - id: read_organization_admin_organizations__org_id__get
    intent: Read an organization
    question: What are the details of a specific organization?
  - id: set_sso_admin_organizations__org_id__sso_put
    intent: Link an organization to an SSO provider
    question: How do I connect an organization to its SAML or OIDC single sign-on provider?
  - id: sso_discover_admin_sso_discover_get
    intent: Discover which SSO provider an email uses
    question: Which single sign-on provider does a work email address belong to?
  - id: verify_organization_admin_organizations__org_id__verify_post
    intent: Mark an organization verified or DPA signed
    question: How do I mark an organization as verified?
  - id: create_project_admin_organizations__org_id__projects_post
    intent: Create a project
    question: How do I create a new project for my organization?
  - id: list_projects_admin_organizations__org_id__projects_get
    intent: List projects in an organization
    question: What projects exist under an organization?
  phrasing_ops: 35
  slug: anpheros-com-admin-api
- baseURL: https://platform.anpheros.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Anpheros Search API from anpheros-com — 8 operation(s) for anpheros search.
  name: anpheros-com Anpheros Search API
  phrasing_intents:
  - id: health_search_v1_search_get
    intent: Search symptoms, conditions and treatments
    question: How do I find a condition or treatment by name, synonym or ICD-10 code?
  - id: search_rare_v1_search_rare_get
    intent: Check whether a condition is rare
    question: Is a condition considered rare under EU rules?
  - id: search_popular_v1_search_popular_get
    intent: See popular and trending searches
    question: What are the most popular health searches this week?
  - id: health_term_v1_search__concept_id__get
    intent: Look up one symptom, condition or treatment
    question: How do I get the MedlinePlus summary for a condition?
  - id: condition_terms_v1_terminology_conditions_get
    intent: List conditions and their symptoms and treatments
    question: Which symptoms and treatments are linked to a given condition?
  - id: condition_term_v1_terminology_conditions__concept_id__get
    intent: Look up a condition by concept ID
    question: What does a specific condition concept ID mean in the terminology?
  - id: treatment_terms_v1_terminology_treatments_get
    intent: List treatments and their indications
    question: Which indications are quoted from EMA and FDA labels for a treatment?
  - id: treatment_term_v1_terminology_treatments__concept_id__get
    intent: Look up a treatment by concept ID
    question: What does a specific treatment concept ID mean in the terminology?
  phrasing_ops: 8
  slug: anpheros-com-anpheros-search-api
- baseURL: https://platform.anpheros.com
  baseurl_source: declared
  conformant_ops: 0
  description: The FHIR R4 API from anpheros-com — 18 operation(s) for fhir r4.
  name: anpheros-com FHIR R4 API
  phrasing_intents:
  - id: metadata_fhir_R4_metadata_get
    intent: Get the FHIR R4 CapabilityStatement
    question: What FHIR R4 resources and interactions does the Anpheros platform support?
  - id: codesystem_lookup_fhir_R4_CodeSystem__lookup_get
    intent: Look up a code in a FHIR CodeSystem
    question: How do I get the display text for a code in a terminology system?
  - id: conceptmap_translate_fhir_R4_ConceptMap__translate_get
    intent: Translate a code between terminology systems
    question: How do I map an ICD-10 code to its ICD-11 equivalent?
  - id: valueset_expand_by_url_fhir_R4_ValueSet__expand_get
    intent: Expand a value set by URL
    question: How do I get all the codes included in a value set?
  - id: search_fhir_R4_CodeSystem_get
    intent: Search FHIR CodeSystem resources
    question: Which terminology systems are available in the FHIR server?
  - id: read_fhir_R4_CodeSystem__rid__get
    intent: Read a FHIR CodeSystem resource
    question: What is in a specific terminology system?
  - id: search_fhir_R4_ValueSet_get
    intent: Search FHIR ValueSet resources
    question: Which value sets are available in the FHIR server?
  - id: read_fhir_R4_ValueSet__rid__get
    intent: Read a FHIR ValueSet resource
    question: What codes does a specific value set include?
  phrasing_ops: 21
  slug: anpheros-com-fhir-r4-api
- baseURL: https://platform.anpheros.com
  baseurl_source: declared
  description: The ICD-10 to ICD-11 API from anpheros-com — 3 operation(s) for icd-10 to icd-11.
  name: anpheros-com ICD-10 to ICD-11 API
  phrasing_intents:
  - id: convert_v1_icd_10_to_11__code__get
    intent: Translate an ICD-10 code to ICD-11
    question: What ICD-11 code corresponds to a given ICD-10 code?
  - id: search11_v1_icd_11_search_get
    intent: Search ICD-11 codes and terms
    question: How do I find ICD-11 codes by keyword?
  - id: lookup11_v1_icd_11__code__get
    intent: Look up one ICD-11 code
    question: What does a specific ICD-11 code mean?
  phrasing_ops: 3
  slug: anpheros-com-icd-10-to-icd-11-api
- baseURL: https://platform.anpheros.com
  baseurl_source: declared
  description: The OAuth API from anpheros-com — 3 operation(s) for oauth.
  name: anpheros-com OAuth API
  phrasing_intents:
  - id: authorize_oauth_authorize_get
    intent: Start an OAuth consent flow
    question: How do I send a patient to the Anpheros consent screen?
  - id: token_oauth_token_post
    intent: Exchange an authorization code for tokens
    question: How do I trade an authorization code for an access token?
  - id: revoke_oauth_revoke_post
    intent: Revoke an access or refresh token
    question: How do I revoke a patient's access token?
  phrasing_ops: 3
  slug: anpheros-com-oauth-api
- baseURL: https://platform.anpheros.com
  baseurl_source: declared
  description: The Patient (me) API from anpheros-com — 16 operation(s) for patient (me).
  name: anpheros-com Patient (me) API
  phrasing_intents:
  - id: my_specialties_me_patients__patient_id__specialties_get
    intent: List my records grouped by specialty
    question: Which specialties are my records grouped under?
  - id: my_patients_me_patients_get
    intent: List my records and dependents'
    question: Which records are linked to my patient account?
  - id: my_grants_me_patients__patient_id__grants_get
    intent: List who has access to a record
    question: Who currently has access to a specific patient record?
  - id: my_revoke_me_patients__patient_id__grants__grant_id__revoke_post
    intent: Revoke an app's access to a record
    question: How do I cut off an app's access to a patient record?
  - id: my_access_log_me_patients__patient_id__grants__grant_id__access_log_get
    intent: See what an app read or wrote
    question: What did a specific app read or write to a record?
  - id: create_link_me_patients__patient_id__shl_post
    intent: Create a SMART Health Link (QR)
    question: How do I generate a QR code that shares my summary with a clinic?
  - id: list_links_me_patients__patient_id__shl_get
    intent: List my SMART Health Links
    question: Which SMART Health Links have I created for my record?
  - id: revoke_link_me_patients__patient_id__shl__link_id__revoke_post
    intent: Switch a SMART Health Link off
    question: How do I deactivate a health link I created?
  phrasing_ops: 18
  slug: anpheros-com-patient-me-api
- baseURL: https://platform.anpheros.com
  baseurl_source: declared
  conformant_ops: 0
  description: The REST v1 API from anpheros-com — 36 operation(s) for rest v1.
  name: anpheros-com REST v1 API
  phrasing_intents:
  - id: list_patients_v1_patients_get
    intent: List patients in a project
    question: Which patients can my project see?
  - id: create_patient_v1_patients_post
    intent: Create a patient
    question: How do I add a new patient to my project?
  - id: read_patient_v1_patients__patient_id__get
    intent: Read a patient
    question: What demographics are stored for a patient?
  - id: update_patient_v1_patients__patient_id__put
    intent: Update a patient's demographics
    question: How do I correct a patient's name or birth date?
  - id: list_observations_v1_patients__patient_id__observations_get
    intent: List a patient's observations
    question: What vital signs or lab results are on file for a patient?
  - id: create_observations_v1_patients__patient_id__observations_post
    intent: Record an observation
    question: How do I add a blood pressure reading for a patient?
  - id: read_observations_v1_observations__item_id__get
    intent: Read an observation
    question: What value and date does a specific observation have?
  - id: delete_observations_v1_observations__item_id__delete
    intent: Delete an observation
    question: How do I remove an erroneous observation?
  phrasing_ops: 46
  slug: anpheros-com-rest-v1-api
- baseURL: https://platform.anpheros.com
  baseurl_source: declared
  description: The SMART Health Links API from anpheros-com — 2 operation(s) for smart health links.
  name: anpheros-com SMART Health Links API
  phrasing_intents:
  - id: manifest_shl__link_id__post
    intent: Send a SMART Health Link
    question: How do I send a patient's records as a SMART Health Link?
  - id: link_file_shl__link_id__file__token__get
    intent: Download one document from a SMART Health Link
    question: How do I download a single document from a SMART Health Link?
  phrasing_ops: 2
  slug: anpheros-com-smart-health-links-api
- baseURL: https://platform.anpheros.com
  baseurl_source: declared
  description: The Webhooks API from anpheros-com — 8 operation(s) for webhooks.
  name: anpheros-com Webhooks API
  phrasing_intents:
  - id: create_endpoint_v1_webhooks_post
    intent: Register a webhook endpoint
    question: How do I register a URL to receive Anpheros events?
  - id: list_endpoints_v1_webhooks_get
    intent: List webhook endpoints
    question: Which webhook endpoints have I registered?
  - id: event_types_v1_webhooks_event_types_get
    intent: List webhook event types
    question: What events can I subscribe to for webhooks?
  - id: get_endpoint_v1_webhooks__endpoint_id__get
    intent: Get a webhook endpoint
    question: What URL and events does one webhook endpoint have?
  - id: update_endpoint_v1_webhooks__endpoint_id__patch
    intent: Update a webhook endpoint
    question: Can I change the URL or events of an existing webhook?
  - id: delete_endpoint_v1_webhooks__endpoint_id__delete
    intent: Remove a webhook endpoint
    question: How do I stop receiving events by removing a webhook?
  - id: rotate_secret_v1_webhooks__endpoint_id__rotate_post
    intent: Rotate a webhook endpoint's signing secret
    question: How do I rotate the signing secret of a webhook endpoint?
  - id: ping_v1_webhooks__endpoint_id__ping_post
    intent: Send a test event to a webhook
    question: Can I send a test event to my webhook endpoint?
  phrasing_ops: 11
  slug: anpheros-com-webhooks-api
artifact_total: 38
common:
- group: other
  href: https://artifacts.apis.io/anpheros-com/capabilities/anpheros-com-capability-edges.yml
  title: anpheros-com Business Capability Map
  type: CapabilityMap
  url: capabilities/anpheros-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/anpheros-com/agentic-access/anpheros-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/anpheros-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/anpheros-com/rate-limits/anpheros-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/anpheros-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/anpheros-com/plans/anpheros-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/anpheros-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/anpheros-com/rules/anpheros-com-rules.yml
  title: ''
  type: Spectral
  url: rules/anpheros-com-rules.yml
- group: design
  href: https://artifacts.apis.io/anpheros-com/json-ld/anpheros-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/anpheros-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/anpheros-com/vocabulary/anpheros-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/anpheros-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/anpheros-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/anpheros-com/data-model/anpheros-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/anpheros-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/anpheros-com/conventions/anpheros-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/anpheros-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/anpheros-com/conventions/anpheros-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/anpheros-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/anpheros-com/sandbox/anpheros-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/anpheros-com-sandbox.yml
- group: design
  href: https://artifacts.apis.io/anpheros-com/errors/anpheros-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/anpheros-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/anpheros-com/conformance/anpheros-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/anpheros-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/anpheros-com/llms/anpheros-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/anpheros-com-llms.txt
- group: other
  href: https://artifacts.apis.io/anpheros-com/a2a/anpheros-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/anpheros-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/anpheros-com/mcp/anpheros-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/anpheros-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/anpheros-com/well-known/anpheros-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/anpheros-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/anpheros-com/hosts/anpheros-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/anpheros-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/anpheros-com/vendors/anpheros-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/anpheros-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/anpheros-com/packages/anpheros-com-packages.yml
  title: ''
  type: Packages
  url: packages/anpheros-com-packages.yml
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@anpheros/sdk
- group: commercial
  title: ''
  type: Pricing
  url: https://developers.anpheros.com/guides/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/anpheros
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.anpheros.com/guides/getting-started
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.anpheros.com/llms.txt
- group: docs
  title: ''
  type: Documentation
  url: https://developers.anpheros.com/
- group: auth
  href: https://artifacts.apis.io/anpheros-com/scopes/anpheros-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/anpheros-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/anpheros-com/authentication/anpheros-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/anpheros-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/anpheros-com/security/anpheros-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anpheros-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://anpheros.com/
- group: operate
  title: ''
  type: Support
  url: https://anpheros.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://anpheros.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://anpheros.com/terms
- group: docs
  title: ''
  type: APIReference
  url: https://api.anpheros.com/
- group: commercial
  href: https://artifacts.apis.io/anpheros-com/terms/anpheros-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/anpheros-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/anpheros-com/privacy/anpheros-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/anpheros-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/anpheros-com/eligibility/anpheros-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/anpheros-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/anpheros-com/ai-preferences/anpheros-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/anpheros-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/anpheros-com/data-license/anpheros-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/anpheros-com-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/anpheros/agent-skills
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://developers.anpheros.com/openapi.json
  - status: null
    url: https://platform.anpheros.com/openapi.json
  - status: 401
    url: https://developers.anpheros.com/mcp
  - status: 401
    url: https://platform.anpheros.com/mcp
  - status: 200
    url: https://anpheros.com/
  reason: partner-login
  state: gated
created: '2026-10-30'
description: Anpheros provides a free medical records and daily health tracker app for families, allowing symptom logging, medication tracking, and lab result storage. The platform offers a patient‑controlled record system called Anpheros Daily and a HL7 FHIR R4 API for developers to integrate health data. Emphasizing consent‑based sharing, open standards, and secure cloud storage, Anpheros aims to empower individuals to manage and share their health information safely.
finops:
- has_sources: true
  method: derived
  name: anpheros-com Finops
  primary_unit: subscription
  service_category: ''
  slug: anpheros-com-finops
  template: false
image: https://anpheros.com/assets/logo-icon.png
json_schemas:
- name: ApplicationOut
  property_count: 15
  slug: anpheros-com-application-out
- name: Body_bc_authorize_oauth_bc_authorize_post
  property_count: 8
  slug: anpheros-com-body-bc-authorize-oauth-bc-authorize-post
- name: Body_revoke_oauth_revoke_post
  property_count: 3
  slug: anpheros-com-body-revoke-oauth-revoke-post
- name: Body_token_oauth_token_post
  property_count: 11
  slug: anpheros-com-body-token-oauth-token-post
- name: DecisionIn
  property_count: 1
  slug: anpheros-com-decision-in
- name: DocumentOut
  property_count: 15
  slug: anpheros-com-document-out
- name: EndpointIn
  property_count: 3
  slug: anpheros-com-endpoint-in
- name: EndpointPatch
  property_count: 4
  slug: anpheros-com-endpoint-patch
- name: HealthTermOut
  property_count: 22
  slug: anpheros-com-health-term-out
- name: ManifestIn
  property_count: 3
  slug: anpheros-com-manifest-in
- name: ObservationOut
  property_count: 17
  slug: anpheros-com-observation-out
- name: PatternFinding
  property_count: 24
  slug: anpheros-com-pattern-finding
- name: ReleasePrefIn
  property_count: 2
  slug: anpheros-com-release-pref-in
- name: RevokeIn
  property_count: 1
  slug: anpheros-com-revoke-in
- name: ShlIn
  property_count: 6
  slug: anpheros-com-shl-in
- name: SymptomConceptOut
  property_count: 15
  slug: anpheros-com-symptom-concept-out
jsonld:
- class_count: 82
  name: Anpheros Com Context
  property_count: 222
  slug: anpheros-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at developers.anpheros.com.
  name: anpheros-com MCP Server
  slug: anpheros-com-mcp-yml
modified: '2026-10-30'
name: anpheros-com
nav: Providers
network: true
overview: 'anpheros-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Access requests API, Admin API, Anpheros Search API, and 7 more. Tagged areas include Health, Digital Health, FHIR, and Medical Records.


  The anpheros-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  anpheros-com''s developer surface includes sandbox, pricing, getting-started guide, documentation, authentication, support, API reference, and 34 more developer resources.'
plans:
- name: anpheros-com Plans Pricing
  plan_count: 4
  slug: anpheros-com-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 5
  name: anpheros-com Rate Limits
  slug: anpheros-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: anpheros-com API Rules
  rule_count: 14
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 3
  slug: anpheros-com-rules
scopes:
- name: anpheros-com Scopes
  scope_count: 11
  slug: anpheros-com-scopes
  summary_line: 11 scopes · authorizationCode/clientCredentials
score:
  band: strong
  composite: 61.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 12.1
      score: 27.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.05
  coverage:
    artifact_dirs: 44
    catalog_earned: 84.8
    catalog_earned_first_party: 24.0
    catalog_gap: 30.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 22.0
    contract_quality: 69.0
    developer_ergonomics: 70.2
    discoverability: 66.7
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 27.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/anpheros-com/anpheros-com-2026-11-03T120847.png
security:
- kind: authentication
  name: anpheros-com Authentication
  slug: anpheros-com-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: anpheros-com Domain Security
  slug: anpheros-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: oauth-flow
  slug: anpheros-com-oauth
  url: https://artifacts.apis.io/anpheros-com/skills/anpheros-com-oauth.md
- name: patient-summary
  slug: anpheros-com-patient-summary
  url: https://artifacts.apis.io/anpheros-com/skills/anpheros-com-patient-summary.md
slug: anpheros-com
tags:
- Health
- Digital Health
- FHIR
- Medical Records
website: https://anpheros.com/
---
