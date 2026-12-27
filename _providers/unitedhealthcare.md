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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: UnitedHealthcare Agentic Access
  operation_count: 12
  slug: unitedhealthcare-agentic-access
  summary_line: 12 operations · 5 acting
api_count: 2
apis:
- baseURL: https://api.uhcprovider.com
  baseurl_source: declared
  description: Claim pre-check, submission, and inquiry
  name: UnitedHealthcare Claims API
  slug: unitedhealthcare-claims-api
- baseURL: https://api.uhcprovider.com
  baseurl_source: declared
  description: Real-time eligibility and benefit verification
  name: UnitedHealthcare Eligibility API
  slug: unitedhealthcare-eligibility-api
- baseURL: https://api.uhc.com/fhir/R4
  baseurl_source: contract
  description: Drug formulary and coverage information
  name: UnitedHealthcare Formulary API
  slug: unitedhealthcare-formulary-api
- baseURL: https://api.uhc.com/fhir/R4
  baseurl_source: contract
  description: FHIR R4 Patient Access API for member health data
  name: UnitedHealthcare Patient Access API
  slug: unitedhealthcare-patient-access-api
- baseURL: https://api.uhcprovider.com
  baseurl_source: declared
  description: Prior authorization and referral actions
  name: UnitedHealthcare Prior Authorization API
  slug: unitedhealthcare-prior-authorization-api
- baseURL: https://api.uhc.com/fhir/R4
  baseurl_source: contract
  description: FHIR R4 Provider Directory API for network information
  name: UnitedHealthcare Provider Directory API
  slug: unitedhealthcare-provider-directory-api
- baseURL: https://api.uhcprovider.com
  baseurl_source: declared
  description: Provider demographics and directory
  name: UnitedHealthcare Providers API
  slug: unitedhealthcare-providers-api
artifact_total: 60
collections:
- collection_type: open
  name: UnitedHealthcare Interoperability Claims API
  slug: open-unitedhealthcare-claims-api
- collection_type: open
  name: UnitedHealthcare Interoperability Claims Eligibility API
  slug: open-unitedhealthcare-eligibility-api
- collection_type: open
  name: UnitedHealthcare Interoperability Claims Formulary API
  slug: open-unitedhealthcare-formulary-api
- collection_type: open
  name: UnitedHealthcare Interoperability API
  slug: open-unitedhealthcare-interoperability-api
- collection_type: open
  name: UnitedHealthcare Interoperability Claims Patient Access API
  slug: open-unitedhealthcare-patient-access-api
- collection_type: open
  name: UnitedHealthcare Interoperability Claims Prior Authorization API
  slug: open-unitedhealthcare-prior-authorization-api
- collection_type: open
  name: UnitedHealthcare Provider API
  slug: open-unitedhealthcare-provider-api
- collection_type: open
  name: UnitedHealthcare Interoperability Claims Provider Directory API
  slug: open-unitedhealthcare-provider-directory-api
- collection_type: open
  name: UnitedHealthcare Interoperability Claims Providers API
  slug: open-unitedhealthcare-providers-api
common:
- group: commercial
  href: https://artifacts.apis.io/unitedhealthcare/plans/unitedhealthcare-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/unitedhealthcare-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/unitedhealthcare/rate-limits/unitedhealthcare-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/unitedhealthcare-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/unitedhealthcare/finops/unitedhealthcare-finops.yml
  title: ''
  type: FinOps
  url: finops/unitedhealthcare-finops.yml
- group: other
  href: https://artifacts.apis.io/unitedhealthcare/capabilities/unitedhealthcare-capability-edges.yml
  title: UnitedHealthcare Business Capability Map
  type: CapabilityMap
  url: capabilities/unitedhealthcare-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/unitedhealthcare/agentic-access/unitedhealthcare-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/unitedhealthcare-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/unitedhealthcare/security/unitedhealthcare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unitedhealthcare-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/unitedhealthcare/authentication/unitedhealthcare-authentication.yml
  title: ''
  type: Authentication
  url: authentication/unitedhealthcare-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/UnitedHealthCare
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/unitedhealthcare
created: '2025-03-01'
description: UnitedHealthcare is one of the largest health insurance providers in the United States, offering employer-sponsored health benefits, individual and family plans, Medicare and Medicaid plans, and managed care services. UnitedHealthcare provides APIs for healthcare providers through the UHC API Marketplace for eligibility verification, claims management, and prior authorization, and FHIR R4-compliant Interoperability APIs for patient data access and provider directory services per CMS mandates.
examples:
- key_count: 6
  name: Interoperability Fhir Bundle Example
  slug: interoperability-fhir-bundle-example
- key_count: 8
  name: Interoperability Fhir Patient Example
  slug: interoperability-fhir-patient-example
- key_count: 6
  name: Provider Benefit Check Response Example
  slug: provider-benefit-check-response-example
- key_count: 11
  name: Provider Claim Inquiry Response Example
  slug: provider-claim-inquiry-response-example
- key_count: 4
  name: Provider Claim Pre Check Response Example
  slug: provider-claim-pre-check-response-example
- key_count: 14
  name: Provider Eligibility Response Example
  slug: provider-eligibility-response-example
- key_count: 7
  name: Provider Prior Auth Check Response Example
  slug: provider-prior-auth-check-response-example
- key_count: 13
  name: Provider Provider Demographics Example
  slug: provider-provider-demographics-example
finops:
- has_sources: false
  method: generated
  name: UnitedHealthcare Finops
  primary_unit: request
  service_category: API
  slug: unitedhealthcare-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/unitedhealthcare.png
json_schemas:
- name: UnitedHealthcare FHIR Bundle
  property_count: 6
  slug: interoperability-fhir-bundle
- name: UnitedHealthcare FHIR Patient
  property_count: 8
  slug: interoperability-fhir-patient
- name: UnitedHealthcare Benefit Check Request
  property_count: 7
  slug: provider-benefit-check-request
- name: UnitedHealthcare Benefit Check Response
  property_count: 6
  slug: provider-benefit-check-response
- name: UnitedHealthcare Claim Inquiry Request
  property_count: 5
  slug: provider-claim-inquiry-request
- name: UnitedHealthcare Claim Inquiry Response
  property_count: 11
  slug: provider-claim-inquiry-response
- name: UnitedHealthcare Claim Pre-Check Request
  property_count: 7
  slug: provider-claim-pre-check-request
- name: UnitedHealthcare Claim Pre-Check Response
  property_count: 4
  slug: provider-claim-pre-check-response
- name: UnitedHealthcare Eligibility Request
  property_count: 6
  slug: provider-eligibility-request
- name: UnitedHealthcare Eligibility Response
  property_count: 14
  slug: provider-eligibility-response
- name: UnitedHealthcare Prior Auth Check Request
  property_count: 7
  slug: provider-prior-auth-check-request
- name: UnitedHealthcare Prior Auth Check Response
  property_count: 7
  slug: provider-prior-auth-check-response
- name: UnitedHealthcare Provider Demographics
  property_count: 13
  slug: provider-provider-demographics
json_structures:
- name: Interoperability Fhir Bundle Structure
  property_count: 0
  slug: interoperability-fhir-bundle-structure
- name: Interoperability Fhir Patient Structure
  property_count: 0
  slug: interoperability-fhir-patient-structure
- name: Provider Benefit Check Request Structure
  property_count: 0
  slug: provider-benefit-check-request-structure
- name: Provider Benefit Check Response Structure
  property_count: 0
  slug: provider-benefit-check-response-structure
- name: Provider Claim Inquiry Request Structure
  property_count: 0
  slug: provider-claim-inquiry-request-structure
- name: Provider Claim Inquiry Response Structure
  property_count: 0
  slug: provider-claim-inquiry-response-structure
- name: Provider Claim Pre Check Request Structure
  property_count: 0
  slug: provider-claim-pre-check-request-structure
- name: Provider Claim Pre Check Response Structure
  property_count: 0
  slug: provider-claim-pre-check-response-structure
- name: Provider Eligibility Request Structure
  property_count: 0
  slug: provider-eligibility-request-structure
- name: Provider Eligibility Response Structure
  property_count: 0
  slug: provider-eligibility-response-structure
- name: Provider Prior Auth Check Request Structure
  property_count: 0
  slug: provider-prior-auth-check-request-structure
- name: Provider Prior Auth Check Response Structure
  property_count: 0
  slug: provider-prior-auth-check-response-structure
- name: Provider Provider Demographics Structure
  property_count: 0
  slug: provider-provider-demographics-structure
jsonld:
- class_count: 17
  name: Unitedhealthcare Interoperability Api Context
  property_count: 1
  slug: unitedhealthcare-interoperability-api-context
- class_count: 14
  name: Unitedhealthcare Provider Api Context
  property_count: 13
  slug: unitedhealthcare-provider-api-context
layout: provider
modified: '2026-05-19'
name: UnitedHealthcare
nav: Providers
network: true
overview: 'UnitedHealthcare publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Claims API, Eligibility API, Formulary API, and 4 more. Tagged areas include Health Insurance, Healthcare, FHIR, Claims, and Eligibility.


  The UnitedHealthcare catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  UnitedHealthcare''s developer surface includes authentication and 8 more developer resources.'
plans:
- name: UnitedHealthcare Plans Pricing
  plan_count: 3
  slug: unitedhealthcare-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 5
  name: UnitedHealthcare Rate Limits
  slug: unitedhealthcare-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: UnitedHealthcare — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: unitedhealthcare-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: UnitedHealthcare API Rules
  rule_count: 32
  severity_counts:
    error: 13
    hint: 0
    info: 5
    warn: 14
  slug: unitedhealthcare-spectral-rules
score:
  band: thin
  composite: 30.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 16.6
      score: 13.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.63
  coverage:
    artifact_dirs: 17
    catalog_earned: 58.5
    catalog_earned_first_party: 0.0
    catalog_gap: 56.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 66.4
    developer_ergonomics: 20.9
    discoverability: 66.1
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 13.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/unitedhealthcare/unitedhealthcare-2026-06-20T200108.png
security:
- kind: authentication
  name: UnitedHealthcare Authentication
  slug: unitedhealthcare-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: UnitedHealthcare Domain Security
  slug: unitedhealthcare-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: unitedhealthcare
tags:
- Health Insurance
- Healthcare
- FHIR
- Claims
- Eligibility
---
