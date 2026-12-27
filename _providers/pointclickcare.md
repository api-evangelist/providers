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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: PointClickCare Agentic Access
  operation_count: 8
  slug: pointclickcare-agentic-access
  summary_line: 8 operations
api_count: 1
apis:
- description: PointClickCare FHIR API provides HL7 FHIR-compliant access to resident clinical data for post-acute and long-term care settings, supporting interoperability with other healthcare systems and care coor
  name: PointClickCare FHIR API
  slug: pointclickcare-fhir-api
- baseURL: https://api.pointclickcare.com/v2
  baseurl_source: declared
  description: Clinical assessments (MDS, fall risk, etc.)
  name: PointClickCare Assessments API
  slug: pointclickcare-assessments-api
- baseURL: https://api.pointclickcare.com/v2
  baseurl_source: declared
  description: Diagnosis and condition records
  name: PointClickCare Diagnoses API
  slug: pointclickcare-diagnoses-api
- baseURL: https://api.pointclickcare.com/v2
  baseurl_source: declared
  description: Facility and unit management
  name: PointClickCare Facilities API
  slug: pointclickcare-facilities-api
- baseURL: https://api.pointclickcare.com/v2
  baseurl_source: declared
  description: Medication orders and administration records (MAR)
  name: PointClickCare Medications API
  slug: pointclickcare-medications-api
- baseURL: https://api.pointclickcare.com/v2
  baseurl_source: declared
  description: Resident/patient demographics and admission data
  name: PointClickCare Patients API
  slug: pointclickcare-patients-api
- baseURL: https://api.pointclickcare.com/v2
  baseurl_source: declared
  description: Vital signs records
  name: PointClickCare Vitals API
  slug: pointclickcare-vitals-api
artifact_total: 32
collections:
- collection_type: postman
  name: PointClickCare Long-Term Care EHR Assessments API
  slug: postman-pointclickcare-assessments-api
- collection_type: postman
  name: PointClickCare Long-Term Care EHR Assessments Diagnoses API
  slug: postman-pointclickcare-diagnoses-api
- collection_type: postman
  name: PointClickCare Long-Term Care EHR Assessments Facilities API
  slug: postman-pointclickcare-facilities-api
- collection_type: postman
  name: PointClickCare Long-Term Care EHR Assessments Medications API
  slug: postman-pointclickcare-medications-api
- collection_type: postman
  name: PointClickCare Long-Term Care EHR Assessments Patients API
  slug: postman-pointclickcare-patients-api
- collection_type: postman
  name: PointClickCare Long-Term Care EHR Assessments Vitals API
  slug: postman-pointclickcare-vitals-api
- collection_type: open
  name: PointClickCare Long-Term Care EHR Assessments API
  slug: open-pointclickcare-assessments-api
- collection_type: open
  name: PointClickCare Long-Term Care EHR Assessments Diagnoses API
  slug: open-pointclickcare-diagnoses-api
- collection_type: open
  name: PointClickCare Long-Term Care EHR API
  slug: open-pointclickcare-ehr
- collection_type: open
  name: PointClickCare Long-Term Care EHR Assessments Facilities API
  slug: open-pointclickcare-facilities-api
- collection_type: open
  name: PointClickCare Long-Term Care EHR Assessments Medications API
  slug: open-pointclickcare-medications-api
- collection_type: open
  name: PointClickCare Long-Term Care EHR Assessments Patients API
  slug: open-pointclickcare-patients-api
- collection_type: open
  name: PointClickCare Long-Term Care EHR Assessments Vitals API
  slug: open-pointclickcare-vitals-api
common:
- group: agent
  href: https://artifacts.apis.io/pointclickcare/llms/pointclickcare-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pointclickcare-llms.txt
- group: design
  href: https://artifacts.apis.io/pointclickcare/rules/pointclickcare-rules.yml
  title: ''
  type: Spectral
  url: rules/pointclickcare-rules.yml
- group: design
  href: https://artifacts.apis.io/pointclickcare/rules/pointclickcare-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/pointclickcare-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/pointclickcare/json-ld/pointclickcare-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pointclickcare-context.jsonld
- group: design
  href: https://artifacts.apis.io/pointclickcare/vocabulary/pointclickcare-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pointclickcare-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pointclickcare/data-model/pointclickcare-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pointclickcare-data-model.yml
- group: design
  href: https://artifacts.apis.io/pointclickcare/errors/pointclickcare-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pointclickcare-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pointclickcare/conformance/pointclickcare-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pointclickcare-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pointclickcare/well-known/pointclickcare-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pointclickcare-well-known.yml
- group: other
  href: https://artifacts.apis.io/pointclickcare/hosts/pointclickcare-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pointclickcare-hosts.yml
- group: build
  href: https://artifacts.apis.io/pointclickcare/integrations/pointclickcare-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/pointclickcare-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pointclickcare/vendors/pointclickcare-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pointclickcare-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://pointclickcare.com/newsroom/
- group: start
  title: ''
  type: Login
  url: https://pointclickcare.com/login/
- group: commercial
  href: https://artifacts.apis.io/pointclickcare/plans/pointclickcare-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pointclickcare-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pointclickcare/rate-limits/pointclickcare-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pointclickcare-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pointclickcare/finops/pointclickcare-finops.yml
  title: ''
  type: FinOps
  url: finops/pointclickcare-finops.yml
- group: other
  href: https://artifacts.apis.io/pointclickcare/capabilities/pointclickcare-capability-edges.yml
  title: PointClickCare Business Capability Map
  type: CapabilityMap
  url: capabilities/pointclickcare-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/pointclickcare/overview
- group: agent
  href: https://artifacts.apis.io/pointclickcare/agentic-access/pointclickcare-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pointclickcare-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/pointclickcare/security/pointclickcare-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pointclickcare-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/pointclickcare/security/pointclickcare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pointclickcare-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/pointclickcare/authentication/pointclickcare-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pointclickcare-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pointclickcare/scopes/pointclickcare-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/pointclickcare-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pointclickcare
- group: start
  title: ''
  type: Portal
  url: https://developer.pointclickcare.com/spa
- group: docs
  title: ''
  type: Documentation
  url: https://developer.pointclickcare.com/spa
- group: company
  title: ''
  type: Website
  url: https://www.pointclickcare.com/
- group: operate
  title: ''
  type: Support
  url: https://pointclickcare.com/customer-support/
- group: company
  title: ''
  type: Blog
  url: https://pointclickcare.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pointclickcare.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pointclickcare.com/legal/terms-conditions/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.pointclickcare.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PointClickCare
- group: build
  title: ''
  type: Integrations
  url: https://pointclickcare.com/blog/our-markets/marketplace/
- group: commercial
  href: https://artifacts.apis.io/pointclickcare/terms/pointclickcare-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pointclickcare-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pointclickcare/privacy/pointclickcare-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pointclickcare-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pointclickcare/compliance/pointclickcare-compliance.yml
  title: ''
  type: Attestations
  url: compliance/pointclickcare-compliance.yml
- group: other
  href: https://artifacts.apis.io/pointclickcare/eligibility/pointclickcare-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pointclickcare-eligibility.yml
created: '2026-03-18'
description: PointClickCare is the leading cloud-based software platform for the senior care and post-acute care industry, providing electronic health records (EHR), care coordination, financial management, and clinical decision support to skilled nursing facilities, senior living communities, and home health agencies. PointClickCare publishes both a partner EHR API and a HL7 FHIR API for clinical interoperability across the long-term and post-acute care (LTPAC) ecosystem.
finops:
- has_sources: false
  method: generated
  name: PointClickCare Finops
  primary_unit: request
  service_category: API
  slug: pointclickcare-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pointclickcare.png
json_schemas:
- name: PointClickCare Patient
  property_count: 20
  slug: pointclickcare-patient
jsonld:
- class_count: 0
  name: Pointclickcare Context
  property_count: 33
  slug: pointclickcare-context
layout: provider
modified: '2026-05-19'
name: PointClickCare
nav: Providers
network: true
overview: 'PointClickCare publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Assessments API, Diagnoses API, Facilities API, and 4 more. Tagged areas include Healthcare, Long-Term Care, Post-Acute Care, Electronic Health Records, and FHIR.


  The PointClickCare catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  PointClickCare''s developer surface includes authentication, developer portal, documentation, support, engineering blog, and 34 more developer resources.'
plans:
- name: PointClickCare Plans Pricing
  plan_count: 3
  slug: pointclickcare-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 5
  name: PointClickCare Rate Limits
  slug: pointclickcare-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: PointClickCare — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: pointclickcare-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: PointClickCare API Rules
  rule_count: 69
  severity_counts:
    error: 66
    hint: 0
    info: 1
    warn: 2
  slug: pointclickcare-rules
scopes:
- name: PointClickCare Scopes
  scope_count: 3
  slug: pointclickcare-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: developing
  composite: 50.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.67
      facet: regulatory
      mean: 12.1
      score: 29.9
      weight: 0.15
    base: 48.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.84
  coverage:
    artifact_dirs: 41
    catalog_earned: 57.2
    catalog_earned_first_party: 0.0
    catalog_gap: 57.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 55.3
    contract_governance: 22.0
    contract_quality: 64.6
    developer_ergonomics: 38.4
    discoverability: 66.1
    operational_transparency: 31.0
  previous_composite: 50.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 29.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/pointclickcare/pointclickcare-2026-06-20T191845.png
security:
- kind: authentication
  name: PointClickCare Authentication
  slug: pointclickcare-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: PointClickCare Domain Security
  slug: pointclickcare-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: PointClickCare Trust Center
  slug: pointclickcare-trust-center
  summary_line: trust center published
slug: pointclickcare
tags:
- Healthcare
- Long-Term Care
- Post-Acute Care
- Electronic Health Records
- FHIR
- Senior Care
- Interoperability
website: https://www.pointclickcare.com/
---
