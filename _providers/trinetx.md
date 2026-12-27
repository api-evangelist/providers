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
  band: agent-ready
  band_gated_from: agent-native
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
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 1
  name: TriNetX Agentic Access
  operation_count: 73
  slug: trinetx-agentic-access
  summary_line: 73 operations · 19 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://external-api.trinetx.com
  baseurl_source: declared
  description: Consumption
  name: TriNetX Consumption API
  slug: trinetx-consumption-api
- baseURL: https://external-api.trinetx.com
  baseurl_source: declared
  description: Help Agent
  name: TriNetX Help Agent API
  slug: trinetx-help-agent-api
- baseURL: https://external-api.trinetx.com
  baseurl_source: declared
  description: Networks
  name: TriNetX Networks API
  slug: trinetx-networks-api
- baseURL: https://external-api.trinetx.com
  baseurl_source: declared
  description: Queries
  name: TriNetX Queries API
  slug: trinetx-queries-api
- baseURL: https://external-api.trinetx.com
  baseurl_source: declared
  description: Quota
  name: TriNetX Quota API
  slug: trinetx-quota-api
- baseURL: https://external-api.trinetx.com
  baseurl_source: declared
  description: Studies
  name: TriNetX Studies API
  slug: trinetx-studies-api
- baseURL: https://external-api.trinetx.com
  baseurl_source: declared
  description: Term lookup for create-query qualifiers (early access; response shape may change) <SchemaDefinition schemaRef="#/components/schemas/TermLookupResponse" />
  name: TriNetX Terms API
  slug: trinetx-terms-api
- baseURL: https://external-api.trinetx.com
  baseurl_source: declared
  description: User management (early access; URL, parameters, response fields and semantics may change)
  name: TriNetX Users API
  slug: trinetx-users-api
artifact_total: 22
common:
- group: agent
  href: https://artifacts.apis.io/trinetx/agentic-access/trinetx-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trinetx-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/trinetx/rules/trinetx-rules.yml
  title: ''
  type: Spectral
  url: rules/trinetx-rules.yml
- group: design
  href: https://artifacts.apis.io/trinetx/json-ld/trinetx-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/trinetx-context.jsonld
- group: design
  href: https://artifacts.apis.io/trinetx/vocabulary/trinetx-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trinetx-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/trinetx/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/trinetx/data-model/trinetx-data-model.yml
  title: ''
  type: DataModel
  url: data-model/trinetx-data-model.yml
- group: design
  href: https://artifacts.apis.io/trinetx/errors/trinetx-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/trinetx-problem-types.yml
- group: design
  href: https://artifacts.apis.io/trinetx/conformance/trinetx-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trinetx-conformance.yml
- group: agent
  href: https://artifacts.apis.io/trinetx/llms/trinetx-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trinetx-llms.txt
- group: agent
  href: https://artifacts.apis.io/trinetx/well-known/trinetx-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trinetx-well-known.yml
- group: other
  href: https://artifacts.apis.io/trinetx/hosts/trinetx-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/trinetx-hosts.yml
- group: other
  href: https://artifacts.apis.io/trinetx/vendors/trinetx-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/trinetx-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trinetx.com/trust-center/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trinetx.com/trust-center/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trinetx.com/privacy-policy-2023
- group: other
  title: ''
  type: Leadership
  url: https://trinetx.com/leadership
- group: company
  title: ''
  type: Blog
  url: https://trinetx.com/category/blog/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.trinetx.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TriNetX
- group: auth
  href: https://artifacts.apis.io/trinetx/authentication/trinetx-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trinetx-authentication.yml
- group: auth
  href: https://artifacts.apis.io/trinetx/security/trinetx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trinetx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trinetx.com/
created: '2026-12-23'
description: TriNetX provides a global real‑world data platform that connects healthcare organizations, biopharma companies, and researchers with de‑identified patient data to accelerate clinical research and improve outcomes. The company offers solutions such as TriNetX LIVE™, XetaBase®, and EVIDEX® to enable data‑driven insights across therapeutic areas, supporting drug development, epidemiology, and health‑care delivery.
image: https://trinetx.com/wp-content/uploads/2025/10/AdobeStock_621280409.webp
json_schemas:
- name: CreateStudyRequest
  property_count: 21
  slug: trinetx-create-study-request
- name: CreateUserRequest
  property_count: 8
  slug: trinetx-create-user-request
- name: GetStudyResponse
  property_count: 23
  slug: trinetx-get-study-response
- name: GetUserResponse
  property_count: 9
  slug: trinetx-get-user-response
- name: PatchStudyRequest
  property_count: 19
  slug: trinetx-patch-study-request
- name: UpdateStudyRequest
  property_count: 19
  slug: trinetx-update-study-request
jsonld:
- class_count: 120
  name: Trinetx Context
  property_count: 162
  slug: trinetx-context
layout: provider
modified: '2026-12-23'
name: TriNetX
nav: Providers
network: true
overview: 'TriNetX publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Consumption API, Help Agent API, Networks API, and 5 more. Tagged areas include Real-World Data, Healthcare Analytics, Pharma Research, Academic Research, and Clinical Data Network.


  The TriNetX catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TriNetX''s developer surface includes engineering blog, API reference, authentication, and 19 more developer resources.'
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 118
  extends:
  - spectral:oas
  name: TriNetX API Rules
  rule_count: 77
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 14
  slug: trinetx-rules
score:
  band: developing
  composite: 40.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.14
      facet: regulatory
      mean: 12.1
      score: 19.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.27
  coverage:
    artifact_dirs: 20
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 79.4
    developer_ergonomics: 22.7
    discoverability: 75.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 19.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: TriNetX Authentication
  slug: trinetx-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: TriNetX Domain Security
  slug: trinetx-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: trinetx-create-and-retrieve-user
  slug: trinetx-create-and-retrieve-user
  url: https://artifacts.apis.io/trinetx/skills/trinetx-create-and-retrieve-user.md
- name: trinetx-create-study-with-collaborators
  slug: trinetx-create-study-with-collaborators
  url: https://artifacts.apis.io/trinetx/skills/trinetx-create-study-with-collaborators.md
- name: trinetx-run-patient-count-query
  slug: trinetx-run-patient-count-query
  url: https://artifacts.apis.io/trinetx/skills/trinetx-run-patient-count-query.md
slug: trinetx
tags:
- Real-World Data
- Healthcare Analytics
- Pharma Research
- Academic Research
- Clinical Data Network
website: https://trinetx.com/
---
