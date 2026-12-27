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
    openapi_examples: documented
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
  score: 23.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: UnitedHealth Group Agentic Access
  operation_count: 7
  slug: unitedhealth-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- baseURL: https://api.uhc.com/fhir/R4
  baseurl_source: declared
  description: FHIR R4 clinical data including conditions, observations, and medications
  name: UnitedHealth Group Clinical Data API
  slug: unitedhealth-clinical-data-api
- baseURL: https://api.uhc.com/fhir/R4
  baseurl_source: declared
  description: FHIR R4 Drug Formulary API for prescription drug coverage information
  name: UnitedHealth Group Drug Formulary API
  slug: unitedhealth-drug-formulary-api
- baseURL: https://api.uhc.com/fhir/R4
  baseurl_source: declared
  description: FHIR R4 Patient Access API for member health data (CMS-9115-F)
  name: UnitedHealth Group Patient Access API
  slug: unitedhealth-patient-access-api
- baseURL: https://api.uhc.com/fhir/R4
  baseurl_source: declared
  description: FHIR R4 Provider Directory API implementing Da Vinci PDex Plan Net IG
  name: UnitedHealth Group Provider Directory API
  slug: unitedhealth-provider-directory-api
artifact_total: 36
collections:
- collection_type: open
  name: UnitedHealth Group Optum Clinical Data API
  slug: open-unitedhealth-clinical-data-api
- collection_type: open
  name: UnitedHealth Group Optum Clinical Data Drug Formulary API
  slug: open-unitedhealth-drug-formulary-api
- collection_type: open
  name: UnitedHealth Group Optum API
  slug: open-unitedhealth-optum-api
- collection_type: open
  name: UnitedHealth Group Optum Clinical Data Patient Access API
  slug: open-unitedhealth-patient-access-api
- collection_type: open
  name: UnitedHealth Group Optum Clinical Data Provider Directory API
  slug: open-unitedhealth-provider-directory-api
common:
- group: commercial
  href: https://artifacts.apis.io/unitedhealth/plans/unitedhealth-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/unitedhealth-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/unitedhealth/rate-limits/unitedhealth-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/unitedhealth-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/unitedhealth/finops/unitedhealth-finops.yml
  title: ''
  type: FinOps
  url: finops/unitedhealth-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.uhc.com/news-articles/newsroom?cid=vanity-news
- group: other
  href: https://artifacts.apis.io/unitedhealth/capabilities/unitedhealth-capability-edges.yml
  title: UnitedHealth Group Business Capability Map
  type: CapabilityMap
  url: capabilities/unitedhealth-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/unitedhealth/agentic-access/unitedhealth-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/unitedhealth-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/unitedhealth/security/unitedhealth-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/unitedhealth-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/unitedhealth/security/unitedhealth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unitedhealth-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/unitedhealth/authentication/unitedhealth-authentication.yml
  title: ''
  type: Authentication
  url: authentication/unitedhealth-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/unitedhealth-group
created: '2026-03-21'
description: UnitedHealth Group is a diversified health care company with two distinct platforms, UnitedHealthcare for health benefits and Optum for health services, serving more than 100 million people worldwide. The company offers FHIR R4-compliant Interoperability APIs through the Optum platform, providing patient access to health records, claims history, provider directory, and drug formulary data in compliance with CMS Interoperability and Patient Access final rule (CMS-9115-F) and HL7 FHIR standards.
examples:
- key_count: 7
  name: Optum Fhir Bundle Example
  slug: optum-fhir-bundle-example
- key_count: 10
  name: Optum Fhir Coverage Example
  slug: optum-fhir-coverage-example
- key_count: 7
  name: Optum Fhir Medication Knowledge Example
  slug: optum-fhir-medication-knowledge-example
- key_count: 10
  name: Optum Fhir Patient Example
  slug: optum-fhir-patient-example
- key_count: 8
  name: Optum Fhir Practitioner Example
  slug: optum-fhir-practitioner-example
finops:
- has_sources: true
  method: generated
  name: UnitedHealth Group Finops
  primary_unit: ''
  service_category: Healthcare
  slug: unitedhealth-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/unitedhealth.png
json_schemas:
- name: UnitedHealth Group FHIR Bundle
  property_count: 7
  slug: optum-fhir-bundle
- name: UnitedHealth Group FHIR Coverage
  property_count: 11
  slug: optum-fhir-coverage
- name: UnitedHealth Group FHIR ExplanationOfBenefit
  property_count: 11
  slug: optum-fhir-explanation-of-benefit
- name: UnitedHealth Group FHIR MedicationKnowledge
  property_count: 9
  slug: optum-fhir-medication-knowledge
- name: UnitedHealth Group FHIR Patient
  property_count: 8
  slug: optum-fhir-patient
- name: UnitedHealth Group FHIR Practitioner
  property_count: 8
  slug: optum-fhir-practitioner
json_structures:
- name: Optum Fhir Bundle Structure
  property_count: 0
  slug: optum-fhir-bundle-structure
- name: Optum Fhir Coverage Structure
  property_count: 0
  slug: optum-fhir-coverage-structure
- name: Optum Fhir Explanation Of Benefit Structure
  property_count: 0
  slug: optum-fhir-explanation-of-benefit-structure
- name: Optum Fhir Medication Knowledge Structure
  property_count: 0
  slug: optum-fhir-medication-knowledge-structure
- name: Optum Fhir Patient Structure
  property_count: 0
  slug: optum-fhir-patient-structure
- name: Optum Fhir Practitioner Structure
  property_count: 0
  slug: optum-fhir-practitioner-structure
jsonld:
- class_count: 21
  name: Unitedhealth Optum Api Context
  property_count: 1
  slug: unitedhealth-optum-api-context
layout: provider
modified: '2026-10-06'
name: UnitedHealth Group
nav: Providers
network: true
overview: 'UnitedHealth Group publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Clinical Data API, Drug Formulary API, Patient Access API, and 1 more. Tagged areas include Healthcare, Health Insurance, FHIR, Claims, and Interoperability.


  The UnitedHealth Group catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  UnitedHealth Group''s developer surface includes engineering blog, authentication, and 8 more developer resources.'
plans:
- name: UnitedHealth Group Plans Pricing
  plan_count: 1
  slug: unitedhealth-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 2
  name: UnitedHealth Group Rate Limits
  slug: unitedhealth-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: UnitedHealth Group — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: unitedhealth-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: UnitedHealth Group API Rules
  rule_count: 30
  severity_counts:
    error: 13
    hint: 0
    info: 4
    warn: 13
  slug: unitedhealth-spectral-rules
score:
  band: thin
  composite: 32.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 16.6
      score: 23.2
      weight: 0.15
    base: 31.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.66
  coverage:
    artifact_dirs: 18
    catalog_earned: 53.5
    catalog_earned_first_party: 0.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 64.2
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 14.3
  previous_composite: 32.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 23.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/unitedhealth/unitedhealth-2026-06-20T200101.png
security:
- kind: authentication
  name: UnitedHealth Group Authentication
  slug: unitedhealth-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: UnitedHealth Group Domain Security
  slug: unitedhealth-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: UnitedHealth Group Vulnerability Disclosure
  slug: unitedhealth-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: unitedhealth
tags:
- Healthcare
- Health Insurance
- FHIR
- Claims
- Interoperability
- Fortune 100
---
