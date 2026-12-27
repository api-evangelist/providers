---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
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
  name: Tenet Healthcare Agentic Access
  operation_count: 7
  slug: tenet-healthcare-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- description: Revenue cycle management API from Conifer Health Solutions, a Tenet Healthcare subsidiary providing end-to-end RCM services including patient access, health information management, patient financial s
  name: Conifer Health Solutions Revenue Cycle API
  slug: conifer-health-solutions-revenue-cycle-api
- description: 'United Surgical Partners International (USPI) integration APIs for ambulatory surgery center scheduling, patient registration, procedure management, and clinical data exchange. USPI operates over 600 '
  name: USPI Ambulatory Surgery Center API
  slug: uspi-ambulatory-surgery-center-api
- baseURL: https://api.tenethealth.com/fhir/r4
  baseurl_source: declared
  description: Healthcare appointment scheduling and management (FHIR Appointment resource)
  name: Tenet Healthcare Appointments API
  slug: tenet-healthcare-appointments-api
- baseURL: https://api.tenethealth.com/fhir/r4
  baseurl_source: declared
  description: Patient diagnoses, problems, and health concerns (FHIR Condition resource)
  name: Tenet Healthcare Conditions API
  slug: tenet-healthcare-conditions-api
- baseURL: https://api.tenethealth.com/fhir/r4
  baseurl_source: declared
  description: Clinical document references and summaries (FHIR DocumentReference resource)
  name: Tenet Healthcare Documents API
  slug: tenet-healthcare-documents-api
- baseURL: https://api.tenethealth.com/fhir/r4
  baseurl_source: declared
  description: Medication prescriptions and administration records (FHIR MedicationRequest resource)
  name: Tenet Healthcare Medications API
  slug: tenet-healthcare-medications-api
- baseURL: https://api.tenethealth.com/fhir/r4
  baseurl_source: declared
  description: Clinical observations including vital signs, lab results, and assessments (FHIR Observation resource)
  name: Tenet Healthcare Observations API
  slug: tenet-healthcare-observations-api
- baseURL: https://api.tenethealth.com/fhir/r4
  baseurl_source: declared
  description: Patient demographic and administrative information (FHIR Patient resource)
  name: Tenet Healthcare Patients API
  slug: tenet-healthcare-patients-api
artifact_total: 30
collections:
- collection_type: open
  name: Tenet Healthcare FHIR R4 Patient Appointments API
  slug: open-tenet-healthcare-appointments-api
- collection_type: open
  name: Tenet Healthcare FHIR R4 Patient Appointments Conditions API
  slug: open-tenet-healthcare-conditions-api
- collection_type: open
  name: Tenet Healthcare FHIR R4 Patient Appointments Documents API
  slug: open-tenet-healthcare-documents-api
- collection_type: open
  name: Tenet Healthcare FHIR R4 Patient API
  slug: open-tenet-healthcare-fhir
- collection_type: open
  name: Tenet Healthcare FHIR R4 Patient Appointments Medications API
  slug: open-tenet-healthcare-medications-api
- collection_type: open
  name: Tenet Healthcare FHIR R4 Patient Appointments Observations API
  slug: open-tenet-healthcare-observations-api
- collection_type: open
  name: Tenet Healthcare FHIR R4 Patient Appointments Patients API
  slug: open-tenet-healthcare-patients-api
common:
- group: other
  href: https://artifacts.apis.io/tenet-healthcare/capabilities/tenet-healthcare-capability-edges.yml
  title: Tenet Healthcare Business Capability Map
  type: CapabilityMap
  url: capabilities/tenet-healthcare-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/tenet-healthcare/plans/tenet-healthcare-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tenet-healthcare-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tenet-healthcare/rate-limits/tenet-healthcare-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tenet-healthcare-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tenet-healthcare/finops/tenet-healthcare-finops.yml
  title: ''
  type: FinOps
  url: finops/tenet-healthcare-finops.yml
- group: agent
  href: https://artifacts.apis.io/tenet-healthcare/agentic-access/tenet-healthcare-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tenet-healthcare-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tenet-healthcare/security/tenet-healthcare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tenet-healthcare-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tenet-healthcare/authentication/tenet-healthcare-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tenet-healthcare-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tenet-healthcare/scopes/tenet-healthcare-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/tenet-healthcare-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tenet-healthcare
- group: company
  title: ''
  type: Website
  url: https://www.tenethealth.com
- group: company
  title: ''
  type: Website
  url: https://www.tenetcorporate.com
- group: company
  title: ''
  type: Investor Relations
  url: https://ir.tenethealth.com
- group: company
  title: ''
  type: Press Room
  url: https://www.tenethealth.com/news
- group: company
  title: ''
  type: Careers
  url: https://careers.tenethealth.com
- group: other
  title: ''
  type: Conifer Health Solutions
  url: https://www.coniferhealth.com
- group: other
  title: ''
  type: USPI
  url: https://www.uspi.com
- group: design
  href: https://artifacts.apis.io/tenet-healthcare/json-ld/tenet-healthcare-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tenet-healthcare-context.jsonld
- group: docs
  href: https://artifacts.apis.io/tenet-healthcare/json-schema/tenet-healthcare-patient-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/tenet-healthcare-patient-schema.json
- group: docs
  href: https://artifacts.apis.io/tenet-healthcare/json-schema/tenet-healthcare-appointment-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/tenet-healthcare-appointment-schema.json
- group: design
  href: https://artifacts.apis.io/tenet-healthcare/json-structure/tenet-healthcare-patient-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/tenet-healthcare-patient-structure.json
- group: design
  href: https://artifacts.apis.io/tenet-healthcare/rules/tenet-healthcare-rules.yml
  title: ''
  type: SpectralRules
  url: rules/tenet-healthcare-rules.yml
- group: design
  href: https://artifacts.apis.io/tenet-healthcare/vocabulary/tenet-healthcare-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tenet-healthcare-vocabulary.yml
created: '2026-03-21'
description: Tenet Healthcare is a diversified healthcare services company and Fortune 500 organization operating regionally focused, integrated healthcare delivery networks. The company operates acute care hospitals, ambulatory surgery centers (ASCs), and physician practices across the United States through United Surgical Partners International (USPI) and Tenet Health. Tenet also provides revenue cycle management services through Conifer Health Solutions.
examples:
- key_count: 2
  name: Tenet Healthcare Get Patient Example
  slug: tenet-healthcare-get-patient-example
- key_count: 2
  name: Tenet Healthcare List Appointments Example
  slug: tenet-healthcare-list-appointments-example
finops:
- has_sources: true
  method: generated
  name: Tenet Healthcare Finops
  primary_unit: ''
  service_category: Healthcare
  slug: tenet-healthcare-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tenet-healthcare.png
json_schemas:
- name: Tenet Healthcare Appointment
  property_count: 12
  slug: tenet-healthcare-appointment
- name: Tenet Healthcare Patient
  property_count: 13
  slug: tenet-healthcare-patient
json_structures:
- name: Tenet Healthcare Patient Structure
  property_count: 0
  slug: tenet-healthcare-patient-structure
jsonld:
- class_count: 10
  name: Tenet Healthcare Context
  property_count: 12
  slug: tenet-healthcare-context
layout: provider
modified: '2026-05-19'
name: Tenet Healthcare
nav: Providers
network: true
overview: 'Tenet Healthcare publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Appointments API, Conditions API, Documents API, and 5 more. Tagged areas include Healthcare, Hospitals, Ambulatory Surgery Centers, Revenue Cycle Management, and Fortune 500.


  The Tenet Healthcare catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Tenet Healthcare''s developer surface includes authentication and 21 more developer resources.'
plans:
- name: Tenet Healthcare Plans Pricing
  plan_count: 1
  slug: tenet-healthcare-plans-pricing
press:
- date: ''
  title: Tenet to deploy Commure's AI scribe at physician network
  url: https://www.healthcaredive.com/news/tenet-deploys-commure-ai-scribe-physician-network/733663/
- date: ''
  title: Press Release issued on February
  url: https://www.sec.gov/Archives/edgar/data/70318/000007031826000003/thc-20260202exh991.htm
- date: ''
  title: '#WhatsUpTenet Here''s the latest across Tenet Healthcare''s ...'
  url: https://www.facebook.com/tenetglobalbusinesscenter/posts/whatsuptenet-heres-the-latest-across-tenet-healthcares-network-gbcs-mother-compa/905654302216243/
- date: ''
  title: Tenet Announces Accretive Transaction and Previews ...
  url: https://investor.tenethealth.com/press-releases/press-release-details/2026/Tenet-Announces-Accretive-Transaction-and-Previews-Strong-2025-Results/default.aspx
- date: ''
  title: Artificial Intelligence at Tenet Healthcare
  url: https://emerj.com/artificial-intelligence-at-tenet-healthcare/
random_paper: 30
rate_limits:
- limit_count: 1
  name: Tenet Healthcare Rate Limits
  slug: tenet-healthcare-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Tenet Healthcare — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: tenet-healthcare-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Tenet Healthcare API Rules
  rule_count: 10
  severity_counts:
    error: 2
    hint: 0
    info: 3
    warn: 5
  slug: tenet-healthcare-rules
scopes:
- name: Tenet Healthcare Scopes
  scope_count: 6
  slug: tenet-healthcare-scopes
  summary_line: 6 scopes · authorizationCode
score:
  band: thin
  composite: 32.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.34
      facet: regulatory
      mean: 12.1
      score: 21.0
      weight: 0.15
    base: 31.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.58
  coverage:
    artifact_dirs: 22
    catalog_earned: 61.0
    catalog_earned_first_party: 0.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 27.3
    contract_quality: 62.8
    developer_ergonomics: 20.9
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 32.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 21.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/tenet-healthcare/tenet-healthcare-2026-06-20T195114.png
security:
- kind: authentication
  name: Tenet Healthcare Authentication
  slug: tenet-healthcare-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Tenet Healthcare Domain Security
  slug: tenet-healthcare-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: tenet-healthcare
tags:
- Healthcare
- Hospitals
- Ambulatory Surgery Centers
- Revenue Cycle Management
- Fortune 500
website: https://www.tenethealth.com
---
