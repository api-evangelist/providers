---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.6
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 22
  human_in_the_loop: 3
  name: Orion Health Agentic Access
  operation_count: 91
  slug: orion-health-agentic-access
  summary_line: 91 operations · 22 acting · 3 human-in-the-loop
api_count: 4
apis:
- description: Medical platform which allows the development of applications for different healthcare scenarios
  name: Orion Health
  slug: orion-health
- baseURL: https://api.orionhealth.com/population-health
  baseurl_source: contract
  description: Clinical and population health alerts
  name: Orion Health Alerts API
  slug: orion-alerts-api
- baseURL: https://api.orionhealth.com/population-health
  baseurl_source: contract
  description: Population health analytics and reporting
  name: Orion Health Analytics API
  slug: orion-analytics-api
- baseURL: https://api.orionhealth.com/hie
  baseurl_source: contract
  description: Audit log access for compliance
  name: Orion Health Audit API
  slug: orion-audit-api
- baseURL: https://api.orionhealth.com/population-health
  baseurl_source: contract
  description: Care program management and enrollment
  name: Orion Health Care Programs API
  slug: orion-care-programs-api
- baseURL: https://api.orionhealth.com/population-health
  baseurl_source: contract
  description: Patient cohort definition and analysis
  name: Orion Health Cohorts API
  slug: orion-cohorts-api
- baseURL: https://api.orionhealth.com/rhapsody
  baseurl_source: contract
  description: Communication point configuration and management
  name: Orion Health Communication Points API
  slug: orion-communication-points-api
- baseURL: https://api.orionhealth.com/fhir
  baseurl_source: declared
  description: Operations on Condition resources (diagnoses, problems)
  name: Orion Health Condition API
  slug: orion-condition-api
- baseURL: https://api.orionhealth.com/rhapsody
  baseurl_source: contract
  description: Engine configuration management
  name: Orion Health Configuration API
  slug: orion-configuration-api
- baseURL: https://api.orionhealth.com/hie
  baseurl_source: contract
  description: Patient consent management for data sharing
  name: Orion Health Consent API
  slug: orion-consent-api
- baseURL: https://api.orionhealth.com/fhir
  baseurl_source: declared
  description: Operations on DiagnosticReport resources
  name: Orion Health DiagnosticReport API
  slug: orion-diagnosticreport-api
- baseURL: https://api.orionhealth.com/hie
  baseurl_source: contract
  description: Clinical document exchange and retrieval
  name: Orion Health Documents API
  slug: orion-documents-api
- baseURL: https://api.orionhealth.com/fhir
  baseurl_source: declared
  description: Operations on Encounter resources
  name: Orion Health Encounter API
  slug: orion-encounter-api
- baseURL: https://api.orionhealth.com/fhir
  baseurl_source: declared
  description: Operations on Immunization resources
  name: Orion Health Immunization API
  slug: orion-immunization-api
- baseURL: https://api.orionhealth.com/rhapsody
  baseurl_source: contract
  description: Lookup table management for data mapping
  name: Orion Health Lookup Tables API
  slug: orion-lookup-tables-api
- baseURL: https://api.orionhealth.com/rhapsody
  baseurl_source: contract
  description: Message queue monitoring and management
  name: Orion Health Message Queues API
  slug: orion-message-queues-api
- baseURL: https://api.orionhealth.com/rhapsody
  baseurl_source: contract
  description: Message search, inspection, and reprocessing
  name: Orion Health Messages API
  slug: orion-messages-api
- baseURL: https://api.orionhealth.com/fhir
  baseurl_source: declared
  description: Server capability and metadata operations
  name: Orion Health Metadata API
  slug: orion-metadata-api
- baseURL: https://api.orionhealth.com/rhapsody
  baseurl_source: contract
  description: System health and performance monitoring
  name: Orion Health Monitoring API
  slug: orion-monitoring-api
- baseURL: https://api.orionhealth.com/hie
  baseurl_source: contract
  description: Admission, discharge, and transfer notifications
  name: Orion Health Notifications API
  slug: orion-notifications-api
- baseURL: https://api.orionhealth.com/fhir
  baseurl_source: declared
  description: Operations on Observation resources (vitals, labs, etc.)
  name: Orion Health Observation API
  slug: orion-observation-api
- baseURL: https://api.orionhealth.com/fhir
  baseurl_source: declared
  description: Operations on Patient resources
  name: Orion Health Patient API
  slug: orion-patient-api
- baseURL: https://api.orionhealth.com/hie
  baseurl_source: contract
  description: Patient identity matching and cross-referencing (MPI)
  name: Orion Health Patient Identity API
  slug: orion-patient-identity-api
- baseURL: https://api.orionhealth.com/fhir
  baseurl_source: declared
  description: Operations on Procedure resources
  name: Orion Health Procedure API
  slug: orion-procedure-api
- baseURL: https://api.orionhealth.com/hie
  baseurl_source: contract
  description: Provider and organization directory lookups
  name: Orion Health Provider Directory API
  slug: orion-provider-directory-api
- baseURL: https://api.orionhealth.com/population-health
  baseurl_source: contract
  description: Healthcare quality measure tracking
  name: Orion Health Quality Measures API
  slug: orion-quality-measures-api
- baseURL: https://api.orionhealth.com/population-health
  baseurl_source: contract
  description: Patient registry management
  name: Orion Health Registries API
  slug: orion-registries-api
- baseURL: https://api.orionhealth.com/population-health
  baseurl_source: contract
  description: Patient risk scoring and stratification
  name: Orion Health Risk Stratification API
  slug: orion-risk-stratification-api
- baseURL: https://api.orionhealth.com/rhapsody
  baseurl_source: contract
  description: Integration route management
  name: Orion Health Routes API
  slug: orion-routes-api
- baseURL: https://api.orionhealth.com/fhir
  baseurl_source: declared
  description: Operations on AllergyIntolerance resources
  name: Orion Health Allergy Intolerance API
  slug: orion-health-allergy-intolerance-api
- baseURL: https://api.orionhealth.com/fhir
  baseurl_source: declared
  description: Operations on CarePlan resources
  name: Orion Health Care plan API
  slug: orion-health-care-plan-api
- baseURL: https://api.orionhealth.com/fhir
  baseurl_source: declared
  description: Operations on DocumentReference resources
  name: Orion Health Document Reference API
  slug: orion-health-document-reference-api
- baseURL: https://api.orionhealth.com/fhir
  baseurl_source: declared
  description: Operations on MedicationRequest resources
  name: Orion Health Medication Request API
  slug: orion-health-medication-request-api
artifact_total: 126
asyncapis:
- description: 'The Orion Health Rhapsody Integration Engine processes healthcare messages in real-time across connected healthcare systems. This specification describes the event-driven messaging patterns supported '
  name: Orion Health Rhapsody Messaging Events
  slug: orion-health-rhapsody-messaging-asyncapi
collections:
- collection_type: postman
  name: Orion Health FHIR Alerts API
  slug: postman-orion-health-alerts-api
- collection_type: postman
  name: Orion Health FHIR Alerts AllergyIntolerance API
  slug: postman-orion-health-allergyintolerance-api
- collection_type: postman
  name: Orion Health FHIR Alerts Analytics API
  slug: postman-orion-health-analytics-api
- collection_type: postman
  name: Orion Health FHIR Alerts Audit API
  slug: postman-orion-health-audit-api
- collection_type: postman
  name: Orion Health FHIR Alerts Care Programs API
  slug: postman-orion-health-care-programs-api
- collection_type: postman
  name: Orion Health FHIR Alerts CarePlan API
  slug: postman-orion-health-careplan-api
- collection_type: postman
  name: Orion Health FHIR Alerts Cohorts API
  slug: postman-orion-health-cohorts-api
- collection_type: postman
  name: Orion Health FHIR Alerts Communication Points API
  slug: postman-orion-health-communication-points-api
- collection_type: postman
  name: Orion Health FHIR Alerts Condition API
  slug: postman-orion-health-condition-api
- collection_type: postman
  name: Orion Health FHIR Alerts Configuration API
  slug: postman-orion-health-configuration-api
- collection_type: postman
  name: Orion Health FHIR Alerts Consent API
  slug: postman-orion-health-consent-api
- collection_type: postman
  name: Orion Health FHIR Alerts DiagnosticReport API
  slug: postman-orion-health-diagnosticreport-api
- collection_type: postman
  name: Orion Health FHIR Alerts DocumentReference API
  slug: postman-orion-health-documentreference-api
- collection_type: postman
  name: Orion Health FHIR Alerts Documents API
  slug: postman-orion-health-documents-api
- collection_type: postman
  name: Orion Health FHIR Alerts Encounter API
  slug: postman-orion-health-encounter-api
- collection_type: postman
  name: Orion Health FHIR Alerts Immunization API
  slug: postman-orion-health-immunization-api
- collection_type: postman
  name: Orion Health FHIR Alerts Lookup Tables API
  slug: postman-orion-health-lookup-tables-api
- collection_type: postman
  name: Orion Health FHIR Alerts MedicationRequest API
  slug: postman-orion-health-medicationrequest-api
- collection_type: postman
  name: Orion Health FHIR Alerts Message Queues API
  slug: postman-orion-health-message-queues-api
- collection_type: postman
  name: Orion Health FHIR Alerts Messages API
  slug: postman-orion-health-messages-api
- collection_type: postman
  name: Orion Health FHIR Alerts Metadata API
  slug: postman-orion-health-metadata-api
- collection_type: postman
  name: Orion Health FHIR Alerts Monitoring API
  slug: postman-orion-health-monitoring-api
- collection_type: postman
  name: Orion Health FHIR Alerts Notifications API
  slug: postman-orion-health-notifications-api
- collection_type: postman
  name: Orion Health FHIR Alerts Observation API
  slug: postman-orion-health-observation-api
- collection_type: postman
  name: Orion Health FHIR Alerts Patient API
  slug: postman-orion-health-patient-api
- collection_type: postman
  name: Orion Health FHIR Alerts Patient Identity API
  slug: postman-orion-health-patient-identity-api
- collection_type: postman
  name: Orion Health FHIR Alerts Procedure API
  slug: postman-orion-health-procedure-api
- collection_type: postman
  name: Orion Health FHIR Alerts Provider Directory API
  slug: postman-orion-health-provider-directory-api
- collection_type: postman
  name: Orion Health FHIR Alerts Quality Measures API
  slug: postman-orion-health-quality-measures-api
- collection_type: postman
  name: Orion Health FHIR Alerts Registries API
  slug: postman-orion-health-registries-api
- collection_type: postman
  name: Orion Health FHIR Alerts Risk Stratification API
  slug: postman-orion-health-risk-stratification-api
- collection_type: postman
  name: Orion Health FHIR Alerts Routes API
  slug: postman-orion-health-routes-api
- collection_type: open
  name: Orion Health FHIR Alerts API
  slug: open-orion-health-alerts-api
- collection_type: open
  name: Orion Health FHIR Alerts AllergyIntolerance API
  slug: open-orion-health-allergyintolerance-api
- collection_type: open
  name: Orion Health FHIR Alerts Analytics API
  slug: open-orion-health-analytics-api
- collection_type: open
  name: Orion Health FHIR Alerts Audit API
  slug: open-orion-health-audit-api
- collection_type: open
  name: Orion Health FHIR Alerts Care Programs API
  slug: open-orion-health-care-programs-api
- collection_type: open
  name: Orion Health FHIR Alerts CarePlan API
  slug: open-orion-health-careplan-api
- collection_type: open
  name: Orion Health FHIR Alerts Cohorts API
  slug: open-orion-health-cohorts-api
- collection_type: open
  name: Orion Health FHIR Alerts Communication Points API
  slug: open-orion-health-communication-points-api
- collection_type: open
  name: Orion Health FHIR Alerts Condition API
  slug: open-orion-health-condition-api
- collection_type: open
  name: Orion Health FHIR Alerts Configuration API
  slug: open-orion-health-configuration-api
- collection_type: open
  name: Orion Health FHIR Alerts Consent API
  slug: open-orion-health-consent-api
- collection_type: open
  name: Orion Health FHIR Alerts DiagnosticReport API
  slug: open-orion-health-diagnosticreport-api
- collection_type: open
  name: Orion Health FHIR Alerts DocumentReference API
  slug: open-orion-health-documentreference-api
- collection_type: open
  name: Orion Health FHIR Alerts Documents API
  slug: open-orion-health-documents-api
- collection_type: open
  name: Orion Health FHIR Alerts Encounter API
  slug: open-orion-health-encounter-api
- collection_type: open
  name: Orion Health FHIR API
  slug: open-orion-health-fhir
- collection_type: open
  name: Orion Health HIE API
  slug: open-orion-health-hie
- collection_type: open
  name: Orion Health FHIR Alerts Immunization API
  slug: open-orion-health-immunization-api
- collection_type: open
  name: Orion Health FHIR Alerts Lookup Tables API
  slug: open-orion-health-lookup-tables-api
- collection_type: open
  name: Orion Health FHIR Alerts MedicationRequest API
  slug: open-orion-health-medicationrequest-api
- collection_type: open
  name: Orion Health FHIR Alerts Message Queues API
  slug: open-orion-health-message-queues-api
- collection_type: open
  name: Orion Health FHIR Alerts Messages API
  slug: open-orion-health-messages-api
- collection_type: open
  name: Orion Health FHIR Alerts Metadata API
  slug: open-orion-health-metadata-api
- collection_type: open
  name: Orion Health FHIR Alerts Monitoring API
  slug: open-orion-health-monitoring-api
- collection_type: open
  name: Orion Health FHIR Alerts Notifications API
  slug: open-orion-health-notifications-api
- collection_type: open
  name: Orion Health FHIR Alerts Observation API
  slug: open-orion-health-observation-api
- collection_type: open
  name: Orion Health FHIR Alerts Patient API
  slug: open-orion-health-patient-api
- collection_type: open
  name: Orion Health FHIR Alerts Patient Identity API
  slug: open-orion-health-patient-identity-api
- collection_type: open
  name: Orion Health Population Health API
  slug: open-orion-health-population-health
- collection_type: open
  name: Orion Health FHIR Alerts Procedure API
  slug: open-orion-health-procedure-api
- collection_type: open
  name: Orion Health FHIR Alerts Provider Directory API
  slug: open-orion-health-provider-directory-api
- collection_type: open
  name: Orion Health FHIR Alerts Quality Measures API
  slug: open-orion-health-quality-measures-api
- collection_type: open
  name: Orion Health FHIR Alerts Registries API
  slug: open-orion-health-registries-api
- collection_type: open
  name: Orion Health Rhapsody Integration API
  slug: open-orion-health-rhapsody
- collection_type: open
  name: Orion Health FHIR Alerts Risk Stratification API
  slug: open-orion-health-risk-stratification-api
- collection_type: open
  name: Orion Health FHIR Alerts Routes API
  slug: open-orion-health-routes-api
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.orionhealth.io/knowledge-hub/terms/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.orionhealth.io/knowledge-hub/getting-started/
- group: design
  href: https://artifacts.apis.io/orion-health/rules/orion-health-rules.yml
  title: ''
  type: Spectral
  url: rules/orion-health-rules.yml
- group: design
  href: https://artifacts.apis.io/orion-health/rules/orion-health-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/orion-health-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/orion-health/rules/orion-health-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/orion-health-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/orion-health/json-ld/orion-health-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/orion-health-context.jsonld
- group: design
  href: https://artifacts.apis.io/orion-health/vocabulary/orion-health-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/orion-health-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/orion-health/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/orion-health/data-model/orion-health-data-model.yml
  title: ''
  type: DataModel
  url: data-model/orion-health-data-model.yml
- group: design
  href: https://artifacts.apis.io/orion-health/errors/orion-health-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/orion-health-problem-types.yml
- group: design
  href: https://artifacts.apis.io/orion-health/conformance/orion-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/orion-health-conformance.yml
- group: other
  href: https://artifacts.apis.io/orion-health/hosts/orion-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/orion-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/orion-health/vendors/orion-health-vendors.yml
  title: ''
  type: Vendors
  url: vendors/orion-health-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://developer.orionhealth.io/pricing/
- group: commercial
  href: https://artifacts.apis.io/orion-health/plans/orion-health-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/orion-health-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/orion-health/rate-limits/orion-health-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/orion-health-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/orion-health/finops/orion-health-finops.yml
  title: ''
  type: FinOps
  url: finops/orion-health-finops.yml
- group: other
  href: https://artifacts.apis.io/orion-health/capabilities/orion-health-capability-edges.yml
  title: Orion Health Business Capability Map
  type: CapabilityMap
  url: capabilities/orion-health-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/orion-health/security/orion-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orion-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://developer.orionhealth.io/
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: company
  title: ''
  type: Blog
  url: https://www.orionhealth.com/feed/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/orion-health/overview
- group: agent
  href: https://artifacts.apis.io/orion-health/agentic-access/orion-health-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/orion-health-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/orion-health/security/orion-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orion-health-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/orion-health/authentication/orion-health-authentication.yml
  title: ''
  type: Authentication
  url: authentication/orion-health-authentication.yml
- group: auth
  href: https://artifacts.apis.io/orion-health/scopes/orion-health-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/orion-health-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/orion-health
- group: start
  title: ''
  type: Portal
  url: https://developer.orionhealth.io/
- group: operate
  title: ''
  type: Support
  url: https://www.orionhealth.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.orionhealth.com/privacy-policy
- group: operate
  title: ''
  type: Contact
  url: https://www.orionhealth.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.orionhealth.com/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.orionhealth.com
- group: company
  title: ''
  type: Website
  url: https://www.orionhealth.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/orionhealth
- group: operate
  title: ''
  type: Community
  url: https://community.orionhealth.com
- group: agent
  href: https://artifacts.apis.io/orion-health/agentic-access/orion-health-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/orion-health-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/orion-health/security/orion-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orion-health-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/orion-health/authentication/orion-health-authentication.yml
  title: ''
  type: Authentication
  url: authentication/orion-health-authentication.yml
- group: auth
  href: https://artifacts.apis.io/orion-health/scopes/orion-health-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/orion-health-scopes.yml
- group: other
  href: https://artifacts.apis.io/orion-health/privacy/orion-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/orion-health-privacy-policy.yml
created: '2026-05-28'
description: Orion Health provides a comprehensive digital health platform enabling developers to build, integrate, and scale applications across a wide range of healthcare scenarios, including patient engagement, population health management, clinical data exchange, and care coordination. The platform supports standards such as FHIR and HL7, offers sandbox environments, and includes tools for analytics, audit, and care program management, helping organizations modernize their health IT ecosystems.
finops:
- has_sources: true
  method: generated
  name: Orion Health Finops
  primary_unit: ''
  service_category: Healthcare Interoperability
  slug: orion-health-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/orion-health.png
json_schemas:
- name: AllergyIntolerance
  property_count: 10
  slug: orion-health-allergy-intolerance
- name: Bundle
  property_count: 5
  slug: orion-health-bundle
- name: Orion Health Population Health Care Plan
  property_count: 17
  slug: orion-health-care-plan
- name: DocumentReference
  property_count: 8
  slug: orion-health-document-reference
- name: MedicationRequest
  property_count: 10
  slug: orion-health-medication-request
- name: Orion Health FHIR Observation
  property_count: 28
  slug: orion-health-observation
- name: Orion Health FHIR Patient
  property_count: 20
  slug: orion-health-patient
jsonld:
- class_count: 73
  name: Orion Health Context
  property_count: 254
  slug: orion-health-context
- class_count: 5
  name: Orion Health Healthcare Context
  property_count: 17
  slug: orion-health-healthcare-context
layout: provider
modified: '2026-05-28'
name: Orion Health
nav: Providers
network: true
overview: 'Orion Health publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 33 APIs, including Alerts API, Analytics API, Audit API, and 30 more. Tagged areas include Health, Public APIs, Digital Health, Healthcare Platform, and Interoperability.


  The Orion Health catalog on APIs.io includes 1 event-driven AsyncAPI specification, 2 JSON-LD contexts, and 3 Spectral governance rulesets.


  Orion Health''s developer surface includes getting-started guide, pricing, engineering blog, authentication, developer portal, support, and 36 more developer resources.'
plans:
- name: Orion Health Plans Pricing
  plan_count: 1
  slug: orion-health-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 4
  name: Orion Health Rate Limits
  slug: orion-health-rate-limits
rules:
- authorship: generated
  effective_rule_count: 33
  extends:
  - spectral:asyncapi
  name: Orion Health — asyncapi rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: orion-health-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Orion Health — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: orion-health-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 115
  extends:
  - spectral:oas
  name: Orion Health API Rules
  rule_count: 74
  severity_counts:
    error: 63
    hint: 0
    info: 2
    warn: 9
  slug: orion-health-rules
scopes:
- name: Orion Health Scopes
  scope_count: 24
  slug: orion-health-scopes
  summary_line: 24 scopes · authorizationCode/clientCredentials
score:
  band: developing
  composite: 43.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.58
      facet: regulatory
      mean: 12.1
      score: 29.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.11
  coverage:
    artifact_dirs: 33
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.6
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 73.5
    developer_ergonomics: 32.0
    discoverability: 62.5
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 32
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 29.3
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/orion-health/orion-health-2026-06-20T191207.png
security:
- kind: authentication
  name: Orion Health Authentication
  slug: orion-health-authentication
  summary_line: apiKey/http/oauth2 · 4 schemes
- kind: domain-security
  name: Orion Health Domain Security
  slug: orion-health-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 5
skills:
- name: orion-health-create-and-retrieve-cohort
  slug: orion-health-create-and-retrieve-cohort
- name: orion-health-create-and-retrieve-patient
  slug: orion-health-create-and-retrieve-patient
- name: orion-health-documents-workflow
  slug: orion-health-documents-workflow
- name: orion-health-enroll-patient-in-care-program
  slug: orion-health-enroll-patient-in-care-program
- name: orion-health-observation-create-and-retrieve
  slug: orion-health-observation-create-and-retrieve
slug: orion-health
tags:
- Health
- Public APIs
- Digital Health
- Healthcare Platform
- Interoperability
website: https://developer.orionhealth.io/
---
