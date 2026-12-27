---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    operation_distinctiveness: na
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
  score: 25.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Community Health Systems Agentic Access
  operation_count: 4
  slug: community-health-systems-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- description: FHIR R4 read API exposing provider and pharmacy directory data in compliance with CMS interoperability requirements. Third-party applications can search Practitioner, Organization, and Location resour
  name: Community Health Systems Provider Directory API
  slug: provider-directory-api
- baseURL: https://api.chs.net/fhir/r4
  baseurl_source: declared
  description: Adjudicated claims and encounter data
  name: Community Health Systems Claims API
  slug: community-health-systems-claims-api
- baseURL: https://api.chs.net/fhir/r4
  baseurl_source: declared
  description: Formulary and medication data
  name: Community Health Systems Formulary API
  slug: community-health-systems-formulary-api
- baseURL: https://api.chs.net/fhir/r4
  baseurl_source: declared
  description: Patient demographic and clinical data
  name: Community Health Systems Patient API
  slug: community-health-systems-patient-api
- baseURL: https://api.chs.net/fhir/r4
  baseurl_source: declared
  description: Provider information
  name: Community Health Systems Practitioner API
  slug: community-health-systems-practitioner-api
artifact_total: 21
collections:
- collection_type: open
  name: Community Health Systems Patient Access API
  slug: open-chs-patient-access-api
- collection_type: open
  name: Community Health Systems Patient Access Claims API
  slug: open-community-health-systems-claims-api
- collection_type: open
  name: Community Health Systems Patient Access Claims Formulary API
  slug: open-community-health-systems-formulary-api
- collection_type: open
  name: Community Health Systems Access Claims Patient API
  slug: open-community-health-systems-patient-api
- collection_type: open
  name: Community Health Systems Patient Access Claims Practitioner API
  slug: open-community-health-systems-practitioner-api
common:
- group: commercial
  href: https://artifacts.apis.io/community-health-systems/plans/community-health-systems-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/community-health-systems-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/community-health-systems/rate-limits/community-health-systems-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/community-health-systems-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/community-health-systems/finops/community-health-systems-finops.yml
  title: ''
  type: FinOps
  url: finops/community-health-systems-finops.yml
- group: other
  href: https://artifacts.apis.io/community-health-systems/capabilities/community-health-systems-capability-edges.yml
  title: Community Health Systems Business Capability Map
  type: CapabilityMap
  url: capabilities/community-health-systems-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/community-health-systems/agentic-access/community-health-systems-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/community-health-systems-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/community-health-systems/security/community-health-systems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/community-health-systems-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/community-health-systems/authentication/community-health-systems-authentication.yml
  title: ''
  type: Authentication
  url: authentication/community-health-systems-authentication.yml
- group: auth
  href: https://artifacts.apis.io/community-health-systems/scopes/community-health-systems-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/community-health-systems-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/community-health-systems
- group: company
  title: ''
  type: Website
  url: https://www.chs.net
- group: start
  title: ''
  type: PatientPortal
  url: https://www.chs.net/patients-visitors/
- group: company
  title: ''
  type: Investors
  url: https://www.chs.net/investors/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.chs.net/privacy-statement/
- group: other
  title: ''
  type: CMSInteroperability
  url: https://www.cms.gov/regulations-and-guidance/guidance/interoperability/index
- group: other
  title: ''
  type: HL7FHIRR4
  url: https://hl7.org/fhir/R4/
- group: design
  href: https://artifacts.apis.io/community-health-systems/json-ld/community-health-systems-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/community-health-systems-context.jsonld
- group: docs
  href: https://artifacts.apis.io/community-health-systems/json-schema/chs-fhir-bundle-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/chs-fhir-bundle-schema.json
- group: design
  href: https://artifacts.apis.io/community-health-systems/rules/community-health-systems-rules.yml
  title: ''
  type: Spectral
  url: rules/community-health-systems-rules.yml
created: '2026-03-21'
description: Community Health Systems (CHS) is a Fortune 500 hospital operator that owns, leases, and operates general acute care hospitals across the United States. In compliance with the CMS Interoperability and Patient Access Final Rule (CMS-9115-F), CHS publishes FHIR R4 healthcare interoperability APIs that allow third-party applications to access patient demographics and clinical data, adjudicated claims and encounters, formulary information, and provider directory data. The APIs use the HL7 FHIR R4 standard and SMART-on-FHIR authorization for patient-scoped access.
finops:
- has_sources: true
  method: generated
  name: Community Health Systems Finops
  primary_unit: ''
  service_category: Healthcare
  slug: community-health-systems-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/community-health-systems.png
json_schemas:
- name: CHS FHIR Bundle
  property_count: 6
  slug: chs-fhir-bundle
jsonld:
- class_count: 0
  name: Community Health Systems Context
  property_count: 5
  slug: community-health-systems-context
layout: provider
modified: '2026-05-19'
name: Community Health Systems
nav: Providers
network: true
overview: 'Community Health Systems publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Claims API, Formulary API, Patient API, and 2 more. Tagged areas include CMS-9115-F, FHIR, Healthcare, Hospitals, and Interoperability.


  The Community Health Systems catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Community Health Systems'' developer surface includes authentication and 17 more developer resources.'
plans:
- name: Community Health Systems Plans Pricing
  plan_count: 1
  slug: community-health-systems-plans-pricing
press:
- date: ''
  title: Press Releases
  url: https://www.googlecloudpresscorner.com/healthcare-life-sciences?l=25&o=50
- date: ''
  title: Community Health Systems and Denim Health Announce a ...
  url: https://www.businesswire.com/news/home/20241007978867/en/Community-Health-Systems-and-Denim-Health-Announce-a-Development-Partnership-Designed-to-Broadly-Scale-Conversational-AI-Across-the-CHS-Patient-Access-Center
- date: ''
  title: CHS migrates to Google Cloud data platform, adopts ...
  url: https://www.healthcaredive.com/news/community-health-systems-google-cloud-generative-AI/706130/
- date: ''
  title: Community Health Systems, Inc. Announces Third Quarter ...
  url: https://chsnet.gcs-web.com/news-releases/news-release-details/community-health-systems-inc-announces-third-quarter-ended-2
- date: ''
  title: Community Health Systems Completes Data Migration and ...
  url: https://www.prnewswire.com/news-releases/community-health-systems-completes-data-migration-and-implements-new-generative-ai-innovations-with-google-cloud-302048799.html
random_paper: 29
rate_limits:
- limit_count: 1
  name: Community Health Systems Rate Limits
  slug: community-health-systems-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Community Health Systems — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: community-health-systems-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Community Health Systems API Rules
  rule_count: 9
  severity_counts:
    error: 4
    hint: 0
    info: 1
    warn: 4
  slug: community-health-systems-rules
scopes:
- name: Community Health Systems Scopes
  scope_count: 2
  slug: community-health-systems-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: thin
  composite: 27.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.47
      facet: regulatory
      mean: 12.1
      score: 21.9
      weight: 0.15
    base: 26.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.62
  coverage:
    artifact_dirs: 19
    catalog_earned: 50.5
    catalog_earned_first_party: 0.0
    catalog_gap: 64.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 56.4
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 27.6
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
    regime: Health
    regime_id: health
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/community-health-systems/community-health-systems-2026-06-20T174823.png
security:
- kind: authentication
  name: Community Health Systems Authentication
  slug: community-health-systems-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Community Health Systems Domain Security
  slug: community-health-systems-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: community-health-systems
tags:
- CMS-9115-F
- FHIR
- Healthcare
- Hospitals
- Interoperability
- Patient Access
- Provider Directory
- SMART on FHIR
- Fortune 500
website: https://www.chs.net
---
