---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
  score: 27.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: CharmHealth Agentic Access
  operation_count: 15
  slug: charmhealth-agentic-access
  summary_line: 15 operations
api_count: 1
apis:
- baseURL: https://ehr2.charmtracker.com/api/ehr/v2/fhir
  baseurl_source: declared
  description: Scheduled appointments
  name: CharmHealth Appointment API
  slug: charmhealth-appointment-api
- baseURL: https://ehr2.charmtracker.com/api/ehr/v2/fhir
  baseurl_source: declared
  conformant_ops: 0
  description: Server capability statement
  name: CharmHealth Capability API
  slug: charmhealth-capability-api
- baseURL: https://ehr2.charmtracker.com/api/ehr/v2/fhir
  baseurl_source: declared
  description: Care teams
  name: CharmHealth CareTeam API
  slug: charmhealth-careteam-api
- baseURL: https://ehr2.charmtracker.com/api/ehr/v2/fhir
  baseurl_source: declared
  description: Diagnoses and problems
  name: CharmHealth Condition API
  slug: charmhealth-condition-api
- baseURL: https://ehr2.charmtracker.com/api/ehr/v2/fhir
  baseurl_source: declared
  description: Patient encounters and visits
  name: CharmHealth Encounter API
  slug: charmhealth-encounter-api
- baseURL: https://ehr2.charmtracker.com/api/ehr/v2/fhir
  baseurl_source: declared
  description: Immunization records
  name: CharmHealth Immunization API
  slug: charmhealth-immunization-api
- baseURL: https://ehr2.charmtracker.com/api/ehr/v2/fhir
  baseurl_source: declared
  description: Vital signs, lab results, and clinical observations
  name: CharmHealth Observation API
  slug: charmhealth-observation-api
- baseURL: https://ehr2.charmtracker.com/api/ehr/v2/fhir
  baseurl_source: declared
  description: Provider organizations
  name: CharmHealth Organization API
  slug: charmhealth-organization-api
- baseURL: https://ehr2.charmtracker.com/api/ehr/v2/fhir
  baseurl_source: declared
  description: Patient demographic resource
  name: CharmHealth Patient API
  slug: charmhealth-patient-api
- baseURL: https://ehr2.charmtracker.com/api/ehr/v2/fhir
  baseurl_source: declared
  description: Care providers
  name: CharmHealth Practitioner API
  slug: charmhealth-practitioner-api
- baseURL: https://ehr2.charmtracker.com/api/ehr/v2/fhir
  baseurl_source: declared
  description: Patient allergies and intolerances
  name: CharmHealth Allergy Intolerance API
  slug: charmhealth-allergy-intolerance-api
- baseURL: https://ehr2.charmtracker.com/api/ehr/v2/fhir
  baseurl_source: declared
  description: Care plans
  name: CharmHealth Care plan API
  slug: charmhealth-care-plan-api
- baseURL: https://ehr2.charmtracker.com/api/ehr/v2/fhir
  baseurl_source: declared
  description: Clinical documents
  name: CharmHealth Document Reference API
  slug: charmhealth-document-reference-api
- baseURL: https://ehr2.charmtracker.com/api/ehr/v2/fhir
  baseurl_source: declared
  description: Medication orders
  name: CharmHealth Medication Request API
  slug: charmhealth-medication-request-api
artifact_total: 55
collections:
- collection_type: postman
  name: CharmHealth FHIR AllergyIntolerance API
  slug: postman-charmhealth-allergyintolerance-api
- collection_type: postman
  name: CharmHealth FHIR AllergyIntolerance Appointment API
  slug: postman-charmhealth-appointment-api
- collection_type: postman
  name: CharmHealth FHIR AllergyIntolerance Capability API
  slug: postman-charmhealth-capability-api
- collection_type: postman
  name: CharmHealth FHIR AllergyIntolerance CarePlan API
  slug: postman-charmhealth-careplan-api
- collection_type: postman
  name: CharmHealth FHIR AllergyIntolerance CareTeam API
  slug: postman-charmhealth-careteam-api
- collection_type: postman
  name: CharmHealth FHIR AllergyIntolerance Condition API
  slug: postman-charmhealth-condition-api
- collection_type: postman
  name: CharmHealth FHIR AllergyIntolerance DocumentReference API
  slug: postman-charmhealth-documentreference-api
- collection_type: postman
  name: CharmHealth FHIR AllergyIntolerance Encounter API
  slug: postman-charmhealth-encounter-api
- collection_type: postman
  name: CharmHealth FHIR AllergyIntolerance Immunization API
  slug: postman-charmhealth-immunization-api
- collection_type: postman
  name: CharmHealth FHIR AllergyIntolerance MedicationRequest API
  slug: postman-charmhealth-medicationrequest-api
- collection_type: postman
  name: CharmHealth FHIR AllergyIntolerance Observation API
  slug: postman-charmhealth-observation-api
- collection_type: postman
  name: CharmHealth FHIR AllergyIntolerance Organization API
  slug: postman-charmhealth-organization-api
- collection_type: postman
  name: CharmHealth FHIR AllergyIntolerance Patient API
  slug: postman-charmhealth-patient-api
- collection_type: postman
  name: CharmHealth FHIR AllergyIntolerance Practitioner API
  slug: postman-charmhealth-practitioner-api
- collection_type: open
  name: CharmHealth FHIR AllergyIntolerance API
  slug: open-charmhealth-allergyintolerance-api
- collection_type: open
  name: CharmHealth FHIR AllergyIntolerance Appointment API
  slug: open-charmhealth-appointment-api
- collection_type: open
  name: CharmHealth FHIR AllergyIntolerance Capability API
  slug: open-charmhealth-capability-api
- collection_type: open
  name: CharmHealth FHIR AllergyIntolerance CarePlan API
  slug: open-charmhealth-careplan-api
- collection_type: open
  name: CharmHealth FHIR AllergyIntolerance CareTeam API
  slug: open-charmhealth-careteam-api
- collection_type: open
  name: CharmHealth FHIR AllergyIntolerance Condition API
  slug: open-charmhealth-condition-api
- collection_type: open
  name: CharmHealth FHIR AllergyIntolerance DocumentReference API
  slug: open-charmhealth-documentreference-api
- collection_type: open
  name: CharmHealth FHIR AllergyIntolerance Encounter API
  slug: open-charmhealth-encounter-api
- collection_type: open
  name: CharmHealth FHIR API
  slug: open-charmhealth-fhir-api
- collection_type: open
  name: CharmHealth FHIR AllergyIntolerance Immunization API
  slug: open-charmhealth-immunization-api
- collection_type: open
  name: CharmHealth FHIR AllergyIntolerance MedicationRequest API
  slug: open-charmhealth-medicationrequest-api
- collection_type: open
  name: CharmHealth FHIR AllergyIntolerance Observation API
  slug: open-charmhealth-observation-api
- collection_type: open
  name: CharmHealth FHIR AllergyIntolerance Organization API
  slug: open-charmhealth-organization-api
- collection_type: open
  name: CharmHealth FHIR AllergyIntolerance Patient API
  slug: open-charmhealth-patient-api
- collection_type: open
  name: CharmHealth FHIR AllergyIntolerance Practitioner API
  slug: open-charmhealth-practitioner-api
common:
- group: commercial
  href: https://artifacts.apis.io/charmhealth/plans/charmhealth-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/charmhealth-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/charmhealth/rate-limits/charmhealth-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/charmhealth-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/charmhealth/finops/charmhealth-finops.yml
  title: ''
  type: FinOps
  url: finops/charmhealth-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://go.charmhealth.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://go.charmhealth.com/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/charmhealth/capabilities/charmhealth-capability-edges.yml
  title: CharmHealth Business Capability Map
  type: CapabilityMap
  url: capabilities/charmhealth-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/charmhealth/overview
- group: agent
  href: https://artifacts.apis.io/charmhealth/agentic-access/charmhealth-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/charmhealth-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/charmhealth/security/charmhealth-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/charmhealth-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/charmhealth/security/charmhealth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/charmhealth-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/charmhealth/authentication/charmhealth-authentication.yml
  title: ''
  type: Authentication
  url: authentication/charmhealth-authentication.yml
- group: auth
  href: https://artifacts.apis.io/charmhealth/scopes/charmhealth-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/charmhealth-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CharmHealth
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/charmhealth
- group: company
  title: ''
  type: Website
  url: https://www.charmhealth.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.charmhealth.com/resources/fhir/index.html
- group: other
  title: ''
  type: Developer
  url: https://www.charmhealth.com/developer/
- group: company
  title: ''
  type: News
  url: https://www.charmhealth.com/ehr/ehr-trade-shows.html
- group: operate
  title: ''
  type: PressReleases
  url: https://www.charmhealth.com/ehr/press-release.html
- group: other
  title: ''
  type: CaseStudies
  url: https://casestudy.charmhealth.com/charmhealth-case-study-landing-page/
- group: company
  title: ''
  type: Blog
  url: https://www.charmhealth.com/blog/
- group: company
  title: ''
  type: Newsletter
  url: https://www.charmhealth.com/newsletter/
- group: learn
  title: ''
  type: Webinars
  url: https://www.charmhealth.com/ehr/webinar.html
- group: commercial
  title: ''
  type: Pricing
  url: https://www.charmhealth.com/ehr/ehr-pricing.html
- group: operate
  title: ''
  type: Support
  url: https://www.charmhealth.com/support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.charmhealth.com/ehr/termsofservice.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.charmhealth.com/privacy-policy.html
- group: design
  href: https://artifacts.apis.io/charmhealth/json-ld/charmhealth-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/charmhealth-context.jsonld
- group: docs
  href: https://artifacts.apis.io/charmhealth/json-schema/charmhealth-patient-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/charmhealth-patient-schema.json
- group: docs
  href: https://artifacts.apis.io/charmhealth/json-schema/charmhealth-observation-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/charmhealth-observation-schema.json
- group: commercial
  href: https://artifacts.apis.io/charmhealth/terms/charmhealth-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/charmhealth-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/charmhealth/privacy/charmhealth-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/charmhealth-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/charmhealth/eligibility/charmhealth-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/charmhealth-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/charmhealth/ai-preferences/charmhealth-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/charmhealth-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/charmhealth/data-license/charmhealth-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/charmhealth-data-license.yml
created: '2025-02-21'
description: CharmHealth is a healthcare technology platform offering Electronic Health Records (EHR), Practice Management, Revenue Cycle Management, Patient Engagement, and TeleHealth tooling. CharmHealth exposes an HL7 FHIR R4 API conformant to the US Core Implementation Guide that lets third-party applications query patient medical records, manage clinical resources, and integrate with the EHR using SMART on FHIR OAuth 2.0 authorization.
finops:
- has_sources: false
  method: generated
  name: CharmHealth Finops
  primary_unit: request
  service_category: API
  slug: charmhealth-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/charmhealth.png
json_schemas:
- name: CharmHealth FHIR Observation
  property_count: 8
  slug: charmhealth-observation
- name: CharmHealth FHIR Patient
  property_count: 8
  slug: charmhealth-patient
jsonld:
- class_count: 0
  name: Charmhealth Context
  property_count: 6
  slug: charmhealth-context
layout: provider
modified: '2026-10-06'
name: CharmHealth
nav: Providers
network: true
overview: 'CharmHealth publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Appointment API, Capability API, CareTeam API, and 11 more. Tagged areas include Electronic Health Records, FHIR, Healthcare, HL7, and Patient Engagement.


  The CharmHealth catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CharmHealth''s developer surface includes engineering blog, authentication, documentation, product news, pricing, support, and 29 more developer resources.'
plans:
- name: CharmHealth Plans Pricing
  plan_count: 3
  slug: charmhealth-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 5
  name: CharmHealth Rate Limits
  slug: charmhealth-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: CharmHealth — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: charmhealth-jsonschema-spectral-rules
scopes:
- name: CharmHealth Scopes
  scope_count: 7
  slug: charmhealth-scopes
  summary_line: 7 scopes · authorizationCode/clientCredentials
score:
  band: developing
  composite: 39.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.85
      facet: regulatory
      mean: 12.1
      score: 37.8
      weight: 0.15
    base: 35.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.81
  coverage:
    artifact_dirs: 26
    catalog_earned: 51.3
    catalog_earned_first_party: 0.0
    catalog_gap: 63.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 9.8
    contract_quality: 55.0
    developer_ergonomics: 10.5
    discoverability: 67.9
    operational_transparency: 21.4
  previous_composite: 39.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 37.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/charmhealth/charmhealth-2026-06-20T174227.png
security:
- kind: authentication
  name: CharmHealth Authentication
  slug: charmhealth-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: CharmHealth Domain Security
  slug: charmhealth-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: CharmHealth Vulnerability Disclosure
  slug: charmhealth-vulnerability-disclosure
  summary_line: no policy recorded
slug: charmhealth
tags:
- Electronic Health Records
- FHIR
- Healthcare
- HL7
- Patient Engagement
- Patients
- SMART on FHIR
- US Core
website: https://www.charmhealth.com/
---
