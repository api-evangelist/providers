---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.4
  scored_at: '2026-12-26'
api_count: 4
apis:
- baseURL: https://sandbox.fhir.elationemr.com
  baseurl_source: declared
  description: The Auth API from Kodjin — 3 operation(s) for auth.
  name: Kodjin Auth API
  slug: kodjin-auth-api
- baseURL: https://sandbox.fhir.elationemr.com
  baseurl_source: declared
  description: The Fhir API from Kodjin — 11 operation(s) for fhir.
  name: Kodjin Fhir API
  slug: kodjin-fhir-api
- baseURL: https://sandbox.fhir.elationemr.com
  baseurl_source: declared
  description: The Patient API from Kodjin — 2 operation(s) for patient.
  name: Kodjin Patient API
  slug: kodjin-patient-api
- baseURL: https://sandbox.fhir.elationemr.com
  baseurl_source: declared
  description: The Terminology API from Kodjin — 1 operation(s) for terminology.
  name: Kodjin Terminology API
  slug: kodjin-terminology-api
artifact_total: 13
common:
- group: design
  href: https://artifacts.apis.io/kodjin/rules/kodjin-rules.yml
  title: ''
  type: Spectral
  url: rules/kodjin-rules.yml
- group: design
  href: https://artifacts.apis.io/kodjin/json-ld/kodjin-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kodjin-context.jsonld
- group: design
  href: https://artifacts.apis.io/kodjin/vocabulary/kodjin-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kodjin-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/kodjin/data-model/kodjin-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kodjin-data-model.yml
- group: operate
  href: https://artifacts.apis.io/kodjin/changelog/kodjin-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/kodjin-changelog.yml
- group: design
  href: https://artifacts.apis.io/kodjin/conventions/kodjin-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kodjin-conventions.yml
- group: design
  href: https://artifacts.apis.io/kodjin/conformance/kodjin-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kodjin-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kodjin/llms/kodjin-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kodjin-llms.txt
- group: agent
  href: https://artifacts.apis.io/kodjin/well-known/kodjin-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kodjin-well-known.yml
- group: other
  href: https://artifacts.apis.io/kodjin/hosts/kodjin-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kodjin-hosts.yml
- group: other
  href: https://artifacts.apis.io/kodjin/vendors/kodjin-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kodjin-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kodjin.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kodjin.com/privacy-policy/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.kodjin.com
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.kodjin.com/changelog/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.kodjin.com/uscdi_v3/getting-started-with-standartized-api/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.kodjin.com/
- group: auth
  href: https://artifacts.apis.io/kodjin/security/kodjin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kodjin-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kodjin.com
- group: company
  title: ''
  type: Blog
  url: https://kodjin.com/blog
- group: commercial
  href: https://artifacts.apis.io/kodjin/terms/kodjin-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kodjin-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kodjin/privacy/kodjin-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kodjin-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kodjin/eligibility/kodjin-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kodjin-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/kodjin/ai-preferences/kodjin-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/kodjin-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/kodjin/data-license/kodjin-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kodjin-data-license.yml
coverage:
  checked: '2026-10-14'
  detail: No OpenAPI or other machine‑readable contract was found on the provider's API hosts.
  evidence:
  - status: 0
    url: https://api.kodjin.com/openapi.json
  - status: 404
    url: https://dev.kodjin.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-13'
description: Kodjin offers an AI‑powered healthcare data platform that unifies clinical data across systems, enables interoperability, and supports advanced analytics, AI, and smarter decisions. It provides a FHIR‑based data warehouse, ETL tools, and Kubernetes‑based deployment options for cloud or on‑premise environments, targeting healthcare organizations seeking integrated data solutions.
image: https://kodjin.com/wp-content/uploads/2026/01/kodjinopengraphimage1.png
json_schemas:
- name: GetAuthRealmsFhirClientsRegistrationsOpenidConnectResponse
  property_count: 17
  slug: kodjin-get-auth-realms-fhir-clients-registrations-openid-connect-response
- name: GetFhirVersionsResponse
  property_count: 2
  slug: kodjin-get-fhir-versions-response
- name: PostFhirApplyFhirpathRequest
  property_count: 2
  slug: kodjin-post-fhir-apply-fhirpath-request
- name: PostFhirPatientValidateRequest
  property_count: 10
  slug: kodjin-post-fhir-patient-validate-request
- name: PostFhirReindexRequest
  property_count: 2
  slug: kodjin-post-fhir-reindex-request
- name: PostPatientValidateRequest
  property_count: 2
  slug: kodjin-post-patient-validate-request
jsonld:
- class_count: 7
  name: Kodjin Context
  property_count: 30
  slug: kodjin-context
layout: provider
modified: '2026-10-13'
name: Kodjin
nav: Providers
network: true
overview: 'Kodjin is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including Auth API, Fhir API, Patient API, and 1 more. Tagged areas include Company, Low-Code, Platform, Automation, and Integration.


  The Kodjin catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Kodjin''s developer surface includes changelog, getting-started guide, documentation, engineering blog, and 21 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Kodjin API Rules
  rule_count: 9
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 1
  slug: kodjin-rules
score:
  band: thin
  composite: 32.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.61
  coverage:
    artifact_dirs: 24
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 29.4
    developer_ergonomics: 32.6
    discoverability: 78.6
    operational_transparency: 14.3
  previous_composite: 32.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 5
      marker_coverage: 100.0
      total: 5
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kodjin/kodjin-2026-11-03T134506.png
security:
- kind: domain-security
  name: Kodjin Domain Security
  slug: kodjin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kodjin
tags:
- Company
- Low-Code
- Platform
- Automation
- Integration
website: https://kodjin.com
---
