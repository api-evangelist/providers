---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Jefferson Health Agentic Access
  operation_count: 19
  slug: jefferson-health-agentic-access
  summary_line: 19 operations
api_count: 1
apis:
- description: The legacy Thomas Jefferson University Hospital DSTU2 FHIR endpoint listed in Epic's public R4 endpoint registry under the organization "Jefferson Health". It remains available for backward compatibil
  name: Thomas Jefferson University Hospital FHIR DSTU2 API
  slug: tjuh-fhir-dstu2-api
- description: 'The Jefferson Health Plans (formerly Health Partners Plans) Patient Access FHIR API exposes adjudicated claims, encounter data from providers, formulary data, and certain clinical data to JHP members '
  name: Jefferson Health Plans Patient Access FHIR API
  slug: jhp-patient-access-fhir-api
- description: MyJeffersonHealth is the patient-facing Epic MyChart deployment used by Jefferson Health patients to view test results, message providers, request prescription renewals, schedule appointments, pay bil
  name: MyJeffersonHealth MyChart Patient Portal
  slug: myjeffersonhealth-mychart
- baseURL: https://providerfhirapi.healthpartnersplans.com
  baseurl_source: declared
  conformant_ops: 0
  description: The technical details of an endpoint that can be used for electronic services.
  name: Jefferson Health Endpoint API
  phrasing_intents:
  - id: getEndpoint
    intent: Search Endpoint resources
    question: Which endpoints are registered for an organization?
  - id: getEndpointSearch
    intent: Search Endpoint resources using the search interaction
    question: Can I search endpoints with the search interaction?
  phrasing_ops: 2
  slug: jefferson-health-endpoint-api
- baseURL: https://providerfhirapi.healthpartnersplans.com
  baseurl_source: declared
  conformant_ops: 0
  description: Details and position information for a physical place.
  name: Jefferson Health Location API
  phrasing_intents:
  - id: getLocation
    intent: Search healthcare locations
    question: Which Jefferson Health locations are in a given city?
  - id: getLocationSearch
    intent: Search healthcare locations via _search
    question: Can I search locations by postal code using the _search endpoint?
  phrasing_ops: 2
  slug: jefferson-health-location-api
- baseURL: https://providerfhirapi.healthpartnersplans.com
  baseurl_source: declared
  conformant_ops: 0
  description: A formally or informally recognized grouping of people or organizations.
  name: Jefferson Health Organization API
  phrasing_intents:
  - id: getOrganizationById
    intent: Get one organization
    question: How do I look up a single healthcare organization by ID?
  - id: getOrganization
    intent: Search organizations
    question: Which hospitals or clinics are in a given area?
  - id: getOrganizationSearch
    intent: Search organizations via _search
    question: Is there a _search endpoint for organizations?
  phrasing_ops: 3
  slug: jefferson-health-organization-api
- baseURL: https://providerfhirapi.healthpartnersplans.com
  baseurl_source: declared
  conformant_ops: 0
  description: A person who is directly or indirectly involved in the provisioning of healthcare.
  name: Jefferson Health Practitioner API
  phrasing_intents:
  - id: getPractitionerById
    intent: Get a practitioner
    question: How do I look up a single doctor's profile by ID?
  - id: getPractitioner
    intent: Search practitioners by name
    question: How do I find a doctor by last name?
  - id: getPractitionerSearch
    intent: Search practitioners with _search
    question: Is there a _search endpoint for practitioners?
  phrasing_ops: 3
  slug: jefferson-health-practitioner-api
- baseURL: https://fhir.jefferson.edu/FHIRProxy/api/FHIR/DSTU2
  baseurl_source: declared
  conformant_ops: 0
  description: The OrganizationAffiliation FHIR resource type
  name: Jefferson Health Organization Affiliation API
  phrasing_intents:
  - id: getOrganizationAffiliation
    intent: Find an organization's affiliations
    question: Which organizations participate in a given specialty?
  - id: getOrganizationAffiliationSearch
    intent: Search organization affiliations
    question: How do I search affiliations by specialty and role?
  phrasing_ops: 2
  slug: jefferson-health-organizationaffiliation-api
- baseURL: https://fhir.jefferson.edu/FHIRProxy/api/FHIR/DSTU2
  baseurl_source: declared
  conformant_ops: 0
  description: Server-level operations
  name: Jefferson Health System Level Operations API
  phrasing_intents:
  - id: getMetadata
    intent: Get the server capability statement
    question: What FHIR capabilities does the server advertise?
  phrasing_ops: 1
  slug: jefferson-health-system-level-operations-api
- baseURL: https://fhir.jefferson.edu/FHIRProxy/api/FHIR/DSTU2
  baseurl_source: declared
  conformant_ops: 0
  description: The HealthcareService FHIR resource type
  name: Jefferson Health Healthcare Service API
  phrasing_intents:
  - id: getHealthcareService
    intent: Search HealthcareService resources
    question: Which healthcare services are available in a given location?
  - id: getHealthcareServiceSearch
    intent: Search HealthcareService resources via _search
    question: Is there a _search endpoint for healthcare services?
  phrasing_ops: 2
  slug: jefferson-health-healthcare-service-api
- baseURL: https://fhir.jefferson.edu/FHIRProxy/api/FHIR/DSTU2
  baseurl_source: declared
  conformant_ops: 0
  description: The InsurancePlan FHIR resource type
  name: Jefferson Health Insurance Plan API
  phrasing_intents:
  - id: getInsurancePlan
    intent: Search insurance plans
    question: Which health plans are offered in a given coverage area?
  - id: getInsurancePlanSearch
    intent: Search insurance plans via the search endpoint
    question: Is there a separate search endpoint for insurance plans?
  phrasing_ops: 2
  slug: jefferson-health-insurance-plan-api
- baseURL: https://fhir.jefferson.edu/FHIRProxy/api/FHIR/DSTU2
  baseurl_source: declared
  conformant_ops: 0
  description: The PractitionerRole FHIR resource type
  name: Jefferson Health Practitioner Role API
  phrasing_intents:
  - id: getPractitionerRole
    intent: Search practitioner roles
    question: Which practitioners can perform a given role at an organization?
  - id: getPractitionerRoleSearch
    intent: Search practitioner roles with the search interaction
    question: Is there a search interaction for practitioner roles?
  phrasing_ops: 2
  slug: jefferson-health-practitioner-role-api
artifact_total: 58
collections:
- collection_type: open
  name: Jefferson Health Plans Provider Directory FHIR Allergy Intolerance API
  slug: open-jefferson-health-allergy-intolerance-api
- collection_type: open
  name: Jefferson Health Plans Provider Directory FHIR Allergy Intolerance Bulk Data API
  slug: open-jefferson-health-bulk-data-api
- collection_type: open
  name: Jefferson Health Plans Provider Directory FHIR Allergy Intolerance Condition API
  slug: open-jefferson-health-condition-api
- collection_type: open
  name: Jefferson Health Plans Provider Directory FHIR Allergy Intolerance Document Reference API
  slug: open-jefferson-health-document-reference-api
- collection_type: open
  name: Jefferson Health Plans Provider Directory FHIR Allergy Intolerance Encounter API
  slug: open-jefferson-health-encounter-api
- collection_type: open
  name: Jefferson Health Plans Provider Directory FHIR Allergy Intolerance Endpoint API
  slug: open-jefferson-health-endpoint-api
- collection_type: open
  name: Jefferson Health Plans Provider Directory FHIR Allergy Intolerance Healthcare Service API
  slug: open-jefferson-health-healthcare-service-api
- collection_type: open
  name: Jefferson Health Plans Provider Directory FHIR Allergy Intolerance Insurance Plan API
  slug: open-jefferson-health-insurance-plan-api
- collection_type: open
  name: Jefferson Health Plans Provider Directory FHIR API
  slug: open-jefferson-health-jhp-provider-directory-fhir-api
- collection_type: open
  name: Jefferson Health Plans Provider Directory FHIR Allergy Intolerance Location API
  slug: open-jefferson-health-location-api
- collection_type: open
  name: Jefferson Health Plans Provider Directory FHIR Allergy Intolerance Medication Request API
  slug: open-jefferson-health-medication-request-api
- collection_type: open
  name: Jefferson Health Plans Provider Directory FHIR Allergy Intolerance Metadata API
  slug: open-jefferson-health-metadata-api
- collection_type: open
  name: Jefferson Health Plans Provider Directory FHIR Allergy Intolerance Observation API
  slug: open-jefferson-health-observation-api
- collection_type: open
  name: Jefferson Health Plans Provider Directory FHIR Allergy Intolerance Organization API
  slug: open-jefferson-health-organization-api
- collection_type: open
  name: Jefferson Health Plans Provider Directory FHIR Allergy Intolerance Patient API
  slug: open-jefferson-health-patient-api
- collection_type: open
  name: Jefferson Health Plans Provider Directory FHIR Allergy Intolerance Practitioner API
  slug: open-jefferson-health-practitioner-api
- collection_type: open
  name: Jefferson Health Plans Provider Directory FHIR Allergy Intolerance Practitioner Role API
  slug: open-jefferson-health-practitioner-role-api
- collection_type: open
  name: Thomas Jefferson University Hospital FHIR R4 API
  slug: open-jefferson-health-tjuh-fhir-r4-api
common:
- group: design
  href: https://artifacts.apis.io/jefferson-health/rules/jefferson-health-tjuh-fhir-r4-rules.yml
  title: ''
  type: Spectral
  url: rules/jefferson-health-tjuh-fhir-r4-rules.yml
- group: design
  href: https://artifacts.apis.io/jefferson-health/rules/jefferson-health-rules.yml
  title: ''
  type: Spectral
  url: rules/jefferson-health-rules.yml
- group: design
  href: https://artifacts.apis.io/jefferson-health/rules/jefferson-health-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/jefferson-health-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/jefferson-health/rules/jefferson-health-jhp-provider-directory-fhir-rules.yml
  title: ''
  type: Spectral
  url: rules/jefferson-health-jhp-provider-directory-fhir-rules.yml
- group: operate
  href: https://artifacts.apis.io/jefferson-health/lifecycle/jefferson-health-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/jefferson-health-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/jefferson-health/hosts/jefferson-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jefferson-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/jefferson-health/capabilities/jefferson-health-capability-edges.yml
  title: Jefferson Health Business Capability Map
  type: CapabilityMap
  url: capabilities/jefferson-health-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/jefferson-health/agentic-access/jefferson-health-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/jefferson-health-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/jefferson-health/security/jefferson-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jefferson-health-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/jefferson-health/authentication/jefferson-health-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jefferson-health-authentication.yml
- group: auth
  href: https://artifacts.apis.io/jefferson-health/scopes/jefferson-health-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/jefferson-health-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.jeffersonhealth.org/
- group: start
  title: ''
  type: PatientPortal
  url: https://my.jeffersonhealth.org/
- group: start
  title: ''
  type: PatientPortal
  url: https://mychart.jefferson.edu/
- group: other
  title: ''
  type: MyChartCentral
  url: https://www.jeffersonhealth.org/your-health/my-jefferson-health/mychart-central
- group: other
  title: ''
  type: Locations
  url: https://www.jeffersonhealth.org/locations
- group: commercial
  title: ''
  type: PriceTransparency
  url: https://www.jeffersonhealth.org/pay-my-bill/charge-description
- group: commercial
  title: ''
  type: PriceEstimator
  url: https://www.jeffersonhealth.org/pay-my-bill/price-estimator
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.jeffersonhealth.org/privacy-practices
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.jeffersonhealth.org/privacy-practices/website-terms-of-use
- group: commercial
  title: Jefferson Health website terms and conditions
  type: TermsOfService
  url: https://www.jeffersonhealth.org/terms-and-conditions
- group: other
  title: ''
  type: University
  url: https://www.jefferson.edu/
- group: commercial
  title: ''
  type: HealthPlans
  url: https://www.jeffersonhealthplans.com/
- group: auth
  title: CMS Interoperability and Patient Access Final Rule (CMS-9115-F)
  type: Compliance
  url: https://www.cms.gov/Regulations-and-Guidance/Guidance/Interoperability/index
- group: auth
  title: 21st Century Cures Act ONC Final Rule
  type: Compliance
  url: https://www.healthit.gov/curesrule/
- group: design
  href: https://artifacts.apis.io/jefferson-health/json-ld/jefferson-health-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/jefferson-health-context.jsonld
- group: design
  href: https://artifacts.apis.io/jefferson-health/vocabulary/jefferson-health-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/jefferson-health-vocabulary.yml
- group: docs
  href: https://artifacts.apis.io/jefferson-health/json-schema/jefferson-health-patient-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/jefferson-health-patient-schema.json
- group: docs
  href: https://artifacts.apis.io/jefferson-health/json-schema/jefferson-health-observation-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/jefferson-health-observation-schema.json
- group: docs
  href: https://artifacts.apis.io/jefferson-health/json-schema/jefferson-health-practitioner-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/jefferson-health-practitioner-schema.json
- group: design
  href: https://artifacts.apis.io/jefferson-health/json-structure/jefferson-health-fhir-encounter-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/jefferson-health-fhir-encounter-structure.json
- group: commercial
  href: https://artifacts.apis.io/jefferson-health/plans/jefferson-health-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jefferson-health-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/jefferson-health/finops/jefferson-health-finops.yml
  title: ''
  type: FinOps
  url: finops/jefferson-health-finops.yml
- group: agent
  href: https://artifacts.apis.io/jefferson-health/llms/jefferson-health-llms.txt
  title: Jefferson Health llms.txt (provider-published)
  type: LLMsTxt
  url: llms/jefferson-health-llms.txt
- group: agent
  href: https://artifacts.apis.io/jefferson-health/well-known/jefferson-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jefferson-health-well-known.yml
- group: design
  href: https://artifacts.apis.io/jefferson-health/conformance/jefferson-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jefferson-health-conformance.yml
- group: other
  href: https://artifacts.apis.io/jefferson-health/conformance/jefferson-health-tjuh-fhir-r4-capabilitystatement.json
  title: Thomas Jefferson University Hospital FHIR R4 CapabilityStatement (harvested)
  type: CapabilityStatement
  url: conformance/jefferson-health-tjuh-fhir-r4-capabilitystatement.json
- group: other
  href: https://artifacts.apis.io/jefferson-health/conformance/jefferson-health-jhp-provider-directory-capabilitystatement.json
  title: Jefferson Health Plans Provider Directory CapabilityStatement (harvested)
  type: CapabilityStatement
  url: conformance/jefferson-health-jhp-provider-directory-capabilitystatement.json
- group: design
  href: https://artifacts.apis.io/jefferson-health/errors/jefferson-health-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/jefferson-health-problem-types.yml
- group: design
  href: https://artifacts.apis.io/jefferson-health/lifecycle/jefferson-health-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/jefferson-health-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/jefferson-health/conventions/jefferson-health-conventions.yml
  title: ''
  type: Conventions
  url: conventions/jefferson-health-conventions.yml
- group: design
  href: https://artifacts.apis.io/jefferson-health/data-model/jefferson-health-data-model.yml
  title: ''
  type: DataModel
  url: data-model/jefferson-health-data-model.yml
- group: other
  href: https://artifacts.apis.io/jefferson-health/overlays/jefferson-health-tjuh-fhir-r4-overlay.yaml
  title: Overlay for the Thomas Jefferson University Hospital FHIR R4 API
  type: Overlay
  url: overlays/jefferson-health-tjuh-fhir-r4-overlay.yaml
- group: other
  href: https://artifacts.apis.io/jefferson-health/overlays/jefferson-health-jhp-provider-directory-overlay.yaml
  title: Overlay for the Jefferson Health Plans Provider Directory FHIR API
  type: Overlay
  url: overlays/jefferson-health-jhp-provider-directory-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/jefferson-health/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jefferson-health
- group: start
  title: Jefferson Health Plans SMART on FHIR App Developer Portal
  type: DeveloperPortal
  url: https://appgallery.healthpartnersplans.com/app-gallery/portal/
- group: docs
  title: Jefferson Health Plans Interoperability
  type: Documentation
  url: https://www.jeffersonhealthplans.com/home/about-us/interoperability/
- group: docs
  title: Jefferson Health Plans Developer Resources
  type: APIReference
  url: https://www.jeffersonhealthplans.com/home/about-us/interoperability/developer-resources/
- group: start
  title: Register for API Access
  type: GettingStarted
  url: https://www.jeffersonhealthplans.com/home/about-us/interoperability/register-for-api-access.html
- group: start
  title: Register for the Interoperability Portal
  type: SignUp
  url: https://www.jeffersonhealthplans.com/home/about-us/interoperability/register-for-the-interoperability-portal.html
- group: operate
  title: Interoperability member education FAQ
  type: HelpCenter
  url: https://www.jeffersonhealthplans.com/home/about-us/interoperability/member-education-faq.html
- group: company
  title: Living Well
  type: Blog
  url: https://www.jeffersonhealth.org/your-health/living-well
- group: company
  title: ''
  type: News
  url: https://www.jeffersonhealth.org/about-us/news
- group: auth
  title: Jefferson Health Corporate Compliance
  type: Compliance
  url: https://www.jeffersonhealth.org/about-us/corporate-compliance
- group: commercial
  href: https://artifacts.apis.io/jefferson-health/terms/jefferson-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/jefferson-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/jefferson-health/privacy/jefferson-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/jefferson-health-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/jefferson-health/data-license/jefferson-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/jefferson-health-data-license.yml
created: '2026-05-23'
description: Jefferson Health is a multi-state nonprofit academic health system based in Philadelphia, Pennsylvania, operating more than 30 hospitals and over 700 care sites across eastern Pennsylvania and southern New Jersey as the clinical arm of the broader Jefferson enterprise that also includes Thomas Jefferson University and Jefferson Health Plans (formerly Health Partners Plans). Its patient-facing electronic health record runs on Epic and is branded as MyJeffersonHealth / MyChart, with a CMS-mandated HL7 FHIR R4 API published at fhir.jefferson.edu/FHIRProxy/api/FHIR/R4 that exposes USCDI-aligned clinical resources to third-party patient-access applications via SMART on FHIR and OAuth 2.0. Jefferson Health Plans separately exposes CARIN-aligned Patient Access and Da Vinci Plan-Net Provider Directory FHIR APIs powered by Smile CDR for its insurance members and the public.
examples:
- key_count: 2
  name: Jhp Provider Directory Organization Search Example
  slug: jhp-provider-directory-organization-search-example
- key_count: 2
  name: Jhp Provider Directory Practitioner Search Example
  slug: jhp-provider-directory-practitioner-search-example
- key_count: 2
  name: Tjuh Fhir R4 Observation Search Example
  slug: tjuh-fhir-r4-observation-search-example
- key_count: 2
  name: Tjuh Fhir R4 Patient Search Example
  slug: tjuh-fhir-r4-patient-search-example
- key_count: 2
  name: Tjuh Fhir R4 Smart Configuration Example
  slug: tjuh-fhir-r4-smart-configuration-example
finops:
- has_sources: true
  method: derived
  name: Jefferson Health Finops
  primary_unit: ''
  service_category: ''
  slug: jefferson-health-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/jefferson-health.png
json_schemas:
- name: Bundle
  property_count: 4
  slug: jefferson-health-bundle
- name: CapabilityStatement
  property_count: 4
  slug: jefferson-health-capability-statement
- name: Jefferson Health FHIR R4 Observation (US Core Subset)
  property_count: 9
  slug: jefferson-health-observation
- name: Jefferson Health FHIR R4 Patient (US Core Subset)
  property_count: 7
  slug: jefferson-health-patient
- name: Jefferson Health Plans Plan-Net Practitioner
  property_count: 7
  slug: jefferson-health-practitioner
- name: SmartConfiguration
  property_count: 4
  slug: jefferson-health-smart-configuration
json_structures:
- name: Jefferson Health Fhir Encounter Structure
  property_count: 13
  slug: jefferson-health-fhir-encounter-structure
jsonld:
- class_count: 30
  name: Jefferson Health Context
  property_count: 0
  slug: jefferson-health-context
layout: provider
modified: '2026-08-15'
name: Jefferson Health
nav: Providers
network: true
overview: 'Jefferson Health publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Endpoint API, Location API, Organization API, and 9 more. Tagged areas include Academic Medical Center, CARIN Blue Button, CMS Interoperability, Cures Act, and Da Vinci Plan-Net.


  The Jefferson Health catalog on APIs.io includes 1 JSON-LD context and 4 Spectral governance rulesets.


  Jefferson Health''s developer surface includes authentication, documentation, API reference, getting-started guide, signup flow, engineering blog, product news, and 51 more developer resources.'
plans:
- name: Jefferson Health Plans Pricing
  plan_count: 4
  slug: jefferson-health-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: Jefferson Health Rate Limits
  slug: jefferson-health-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 45
  extends:
  - spectral:oas
  name: Jefferson Health — jhp provider directory fhir rules
  rule_count: 4
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 1
  slug: jefferson-health-jhp-provider-directory-fhir-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Jefferson Health — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: jefferson-health-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Jefferson Health API Rules
  rule_count: 13
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 2
  slug: jefferson-health-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Jefferson Health — tjuh fhir r4 rules
  rule_count: 8
  severity_counts:
    error: 5
    hint: 0
    info: 0
    warn: 3
  slug: jefferson-health-tjuh-fhir-r4-rules
scopes:
- name: Jefferson Health Scopes
  scope_count: 15
  slug: jefferson-health-scopes
  summary_line: 15 scopes · authorizationCode
score:
  band: strong
  composite: 60.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.86
      facet: regulatory
      mean: 12.1
      score: 44.5
      weight: 0.15
    base: 55.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.19
  coverage:
    artifact_dirs: 42
    catalog_earned: 71.8
    catalog_earned_first_party: 12.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 35.6
    contract_quality: 65.8
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 60.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    - jurisdiction: US
      standard: us-core
    - jurisdiction: US
      standard: uscdi
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 44.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/jefferson-health/jefferson-health-2026-06-20T183715.png
security:
- kind: authentication
  name: Jefferson Health Authentication
  slug: jefferson-health-authentication
  summary_line: oauth2/openIdConnect/none · 3 schemes
- kind: domain-security
  name: Jefferson Health Domain Security
  slug: jefferson-health-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: jefferson-health-bulk-data-export
  slug: jefferson-health-bulk-data-export
  url: https://artifacts.apis.io/jefferson-health/skills/jefferson-health-bulk-data-export.md
- name: jefferson-health-capability-discovery
  slug: jefferson-health-capability-discovery
  url: https://artifacts.apis.io/jefferson-health/skills/jefferson-health-capability-discovery.md
- name: jefferson-health-patient-record-retrieval
  slug: jefferson-health-patient-record-retrieval
  url: https://artifacts.apis.io/jefferson-health/skills/jefferson-health-patient-record-retrieval.md
- name: jefferson-health-provider-directory-search
  slug: jefferson-health-provider-directory-search
  url: https://artifacts.apis.io/jefferson-health/skills/jefferson-health-provider-directory-search.md
slug: jefferson-health
tags:
- Academic Medical Center
- CARIN Blue Button
- CMS Interoperability
- Cures Act
- Da Vinci Plan-Net
- Epic
- FHIR
- HL7
- Healthcare
- Hospital System
- My Chart
- OAuth
- Patient Access
- Provider Directory
- SMART on FHIR
- US Core
- USCDI
- Authentication
website: https://www.jeffersonhealth.org/
---
