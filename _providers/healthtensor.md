---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Regard Agentic Access
  operation_count: 20
  slug: healthtensor-agentic-access
  summary_line: 20 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.regard.com
  baseurl_source: declared
  description: The customers API from Regard, for customers.
  name: Regard Customers API
  slug: healthtensor-customers-api
- baseURL: https://api.regard.com
  baseurl_source: declared
  description: The Dragon Copilot API from Regard, for dragon copilot.
  name: Regard Dragon Copilot API
  slug: healthtensor-dragon-copilot-api
- baseURL: https://api.regard.com
  baseurl_source: declared
  description: The emr-auth API from Regard, for emr-auth.
  name: Regard Emr Auth API
  slug: healthtensor-emr-auth-api
- baseURL: https://api.regard.com
  baseurl_source: declared
  description: The hcc-mapping API from Regard, for hcc-mapping.
  name: Regard Hcc Mapping API
  slug: healthtensor-hcc-mapping-api
- baseURL: https://api.regard.com
  baseurl_source: declared
  description: The internal API from Regard, for internal.
  name: Regard Internal API
  slug: healthtensor-internal-api
- baseURL: https://api.regard.com
  baseurl_source: declared
  description: The internal-review API from Regard, for internal-review.
  name: Regard Internal Review API
  slug: healthtensor-internal-review-api
- baseURL: https://api.regard.com
  baseurl_source: declared
  description: The outpatient API from Regard, for outpatient.
  name: Regard Outpatient API
  slug: healthtensor-outpatient-api
- baseURL: https://api.regard.com
  baseurl_source: declared
  description: The patient-hccs API from Regard, for patient-hccs.
  name: Regard Patient Hccs API
  slug: healthtensor-patient-hccs-api
- baseURL: https://api.regard.com
  baseurl_source: declared
  description: The patients API from Regard, for patients.
  name: Regard Patients API
  slug: healthtensor-patients-api
- baseURL: https://api.regard.com
  baseurl_source: declared
  description: The Health Check API from Regard, for health check.
  name: Regard Health Check API
  slug: healthtensor-health-check-api
artifact_total: 23
common:
- group: agent
  href: https://artifacts.apis.io/healthtensor/agentic-access/healthtensor-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/healthtensor-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/healthtensor/rules/healthtensor-rules.yml
  title: ''
  type: Spectral
  url: rules/healthtensor-rules.yml
- group: design
  href: https://artifacts.apis.io/healthtensor/json-ld/healthtensor-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/healthtensor-context.jsonld
- group: design
  href: https://artifacts.apis.io/healthtensor/vocabulary/healthtensor-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/healthtensor-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/healthtensor/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/healthtensor/data-model/healthtensor-data-model.yml
  title: ''
  type: DataModel
  url: data-model/healthtensor-data-model.yml
- group: design
  href: https://artifacts.apis.io/healthtensor/errors/healthtensor-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/healthtensor-problem-types.yml
- group: design
  href: https://artifacts.apis.io/healthtensor/conformance/healthtensor-conformance.yml
  title: ''
  type: Conformance
  url: conformance/healthtensor-conformance.yml
- group: agent
  href: https://artifacts.apis.io/healthtensor/llms/healthtensor-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/healthtensor-llms.txt
- group: other
  href: https://artifacts.apis.io/healthtensor/hosts/healthtensor-hosts.yml
  title: ''
  type: Hosts
  url: hosts/healthtensor-hosts.yml
- group: other
  href: https://artifacts.apis.io/healthtensor/vendors/healthtensor-vendors.yml
  title: ''
  type: Vendors
  url: vendors/healthtensor-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.regard.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://regard.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://regard.com/media
- group: company
  title: ''
  type: Blog
  url: https://regard.com/resources/blog
- group: auth
  href: https://artifacts.apis.io/healthtensor/scopes/healthtensor-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/healthtensor-scopes.yml
- group: auth
  href: https://artifacts.apis.io/healthtensor/authentication/healthtensor-authentication.yml
  title: ''
  type: Authentication
  url: authentication/healthtensor-authentication.yml
- group: auth
  href: https://artifacts.apis.io/healthtensor/security/healthtensor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/healthtensor-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://regard.com
created: '2026-12-03'
description: Regard is an AI-powered clinical documentation platform that assists healthcare providers by automatically generating comprehensive clinical notes, identifying diagnostic opportunities, and optimizing revenue cycle management. Leveraging proprietary machine learning models, Regard integrates with electronic health record systems to surface relevant diagnoses, improve coding accuracy, and reduce claim denials, ultimately enhancing patient care and operational efficiency.
image: https://cdn.prod.website-files.com/6a0437304c683d2c1726ea92/6a5561f29575eedbb1a4052e_regard_open_graph_1200_630.png
json_schemas:
- name: AnalysisRunStatusResponse
  property_count: 6
  slug: healthtensor-analysis-run-status-response
- name: AnalyzePatientRequest
  property_count: 10
  slug: healthtensor-analyze-patient-request
- name: NoteFindingsResponse
  property_count: 3
  slug: healthtensor-note-findings-response
- name: NotesResponse
  property_count: 3
  slug: healthtensor-notes-response
- name: PatientFindingsResponse
  property_count: 2
  slug: healthtensor-patient-findings-response
- name: PatientsSearchRequest
  property_count: 6
  slug: healthtensor-patients-search-request
jsonld:
- class_count: 48
  name: Healthtensor Context
  property_count: 136
  slug: healthtensor-context
layout: provider
modified: '2026-12-03'
name: Regard
nav: Providers
network: true
overview: 'Regard publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Customers API, Dragon Copilot API, Emr Auth API, and 7 more. Tagged areas include Company, Artificial Intelligence, Healthcare, Clinical Documentation, and Revenue Cycle.


  The Regard catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Regard''s developer surface includes support, engineering blog, authentication, and 16 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Regard API Rules
  rule_count: 51
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 12
  slug: healthtensor-rules
scopes:
- name: Regard Scopes
  scope_count: 4
  slug: healthtensor-scopes
  summary_line: 4 scopes · implicit/clientCredentials
score:
  band: thin
  composite: 31.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.96
      facet: regulatory
      mean: 12.1
      score: 18.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.03
  coverage:
    artifact_dirs: 23
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 59.5
    developer_ergonomics: 20.3
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 18.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/healthtensor/healthtensor-2026-12-08T214100.png
security:
- kind: authentication
  name: Regard Authentication
  slug: healthtensor-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Regard Domain Security
  slug: healthtensor-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: healthtensor-analyze-patient
  slug: healthtensor-analyze-patient
  url: https://artifacts.apis.io/healthtensor/skills/healthtensor-analyze-patient.md
slug: healthtensor
tags:
- Company
- Artificial Intelligence
- Healthcare
- Clinical Documentation
- Revenue Cycle
website: https://regard.com
---
