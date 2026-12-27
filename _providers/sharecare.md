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
    agent_skills: false
    agentic_access: false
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
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Sharecare provides health‑related APIs documented on its developer portal, covering real‑age calculations, event streams, and embeddable features.
  name: Sharecare API
  slug: sharecare-api-2
- baseURL: https://gateway.uat.sharecare.com
  baseurl_source: declared
  description: Sharecare API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-17); not the provider's own document.
  name: Sharecare API
  slug: sharecare-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/sharecare/rules/sharecare-rules.yml
  title: ''
  type: Spectral
  url: rules/sharecare-rules.yml
- group: design
  href: https://artifacts.apis.io/sharecare/json-ld/sharecare-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sharecare-context.jsonld
- group: design
  href: https://artifacts.apis.io/sharecare/vocabulary/sharecare-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sharecare-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sharecare/data-model/sharecare-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sharecare-data-model.yml
- group: auth
  href: https://artifacts.apis.io/sharecare/authentication/sharecare-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sharecare-authentication.yml
- group: design
  href: https://artifacts.apis.io/sharecare/conformance/sharecare-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sharecare-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sharecare/llms/sharecare-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sharecare-llms.txt
- group: other
  href: https://artifacts.apis.io/sharecare/hosts/sharecare-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sharecare-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://askmd.sharecare.com/en/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://askmd.sharecare.com/en/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://about.sharecare.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://portal.sharecare.com/
- group: auth
  href: https://artifacts.apis.io/sharecare/security/sharecare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sharecare-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sharecare.com
coverage:
  checked: '2026-12-17'
  detail: Developer portal provides documentation but no public OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://portal.sharecare.com/APIs/overview/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: Sharecare is a digital health platform that connects consumers, employers, health plans, and providers through its AI‑powered AskMD service and a suite of health‑management tools. The company offers personalized health navigation, symptom checking, medication pricing, and real‑time health record integration, aiming to improve care access and outcomes across individuals, enterprises, and public‑sector programs. Sharecare’s solutions combine clinical expertise with data‑driven insights to guide users toward appropriate care, support providers with patient information, and enable health plans to manage benefits efficiently.
json_schemas:
- name: GetRealageAssessmentsAssessmentidRecommendationsResponse
  property_count: 3
  slug: sharecare-get-realage-assessments-assessmentid-recommendations-response
- name: GetRealageAssessmentsAssessmentidRecommendations3895D3Bb5Bb7
  property_count: 3
  slug: sharecare-get-realage-assessments-assessmentid-recommendations3895-d3-bb5-bb7
- name: GetRealageCompletedQuestionsResponse
  property_count: 6
  slug: sharecare-get-realage-completed-questions-response
- name: GetRealageResultResponse
  property_count: 5
  slug: sharecare-get-realage-result-response
- name: GetRealageResult3895D3Bb5Bb74A17B14D35C168A6C51AResponse
  property_count: 8
  slug: sharecare-get-realage-result3895-d3-bb5-bb74-a17-b14-d35-c168-a6-c51-aresponse
- name: PostAccountRegisterRequest
  property_count: 6
  slug: sharecare-post-account-register-request
jsonld:
- class_count: 7
  name: Sharecare Context
  property_count: 24
  slug: sharecare-context
layout: provider
modified: '2026-12-17'
name: Sharecare
nav: Providers
network: true
overview: 'Sharecare is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Digital Health, Artificial Intelligence, and Consumer Health.


  The Sharecare catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Sharecare''s developer surface includes authentication, engineering blog, getting-started guide, and 11 more developer resources.'
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Sharecare API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: sharecare-rules
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.57
      facet: regulatory
      mean: 12.1
      score: 15.9
      weight: 0.15
    base: 24.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.03
  coverage:
    artifact_dirs: 18
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 25.6
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Sharecare Authentication
  slug: sharecare-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Sharecare Domain Security
  slug: sharecare-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sharecare
tags:
- Company
- Health
- Digital Health
- Artificial Intelligence
- Consumer Health
website: https://sharecare.com
---
