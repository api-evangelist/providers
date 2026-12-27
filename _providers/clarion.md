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
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 42.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 1
  name: Clarion Agentic Access
  operation_count: 24
  slug: clarion-agentic-access
  summary_line: 24 operations · 9 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.clarionhealth.com/v1
  baseurl_source: declared
  description: The Call API from Clarion, for call.
  name: Clarion Call API
  slug: clarion-call-api
- baseURL: https://api.clarionhealth.com/v1
  baseurl_source: declared
  description: The Eligibility API from Clarion, for eligibility.
  name: Clarion Eligibility API
  slug: clarion-eligibility-api
- baseURL: https://api.clarionhealth.com/v1
  baseurl_source: declared
  description: The Health API from Clarion, for health.
  name: Clarion Health API
  slug: clarion-health-api
- baseURL: https://api.clarionhealth.com/v1
  baseurl_source: declared
  description: The Patient API from Clarion, for patient.
  name: Clarion Patient API
  slug: clarion-patient-api
- baseURL: https://api.clarionhealth.com/v1
  baseurl_source: declared
  description: The Phone Number API from Clarion, for phone number.
  name: Clarion Phone Number API
  slug: clarion-phone-number-api
- baseURL: https://api.clarionhealth.com/v1
  baseurl_source: declared
  description: The Sequence Manager API from Clarion, for sequence manager.
  name: Clarion Sequence Manager API
  slug: clarion-sequence-manager-api
- baseURL: https://api.clarionhealth.com/v1
  baseurl_source: declared
  description: The Tool API from Clarion, for tool.
  name: Clarion Tool API
  slug: clarion-tool-api
- baseURL: https://api.clarionhealth.com/v1
  baseurl_source: declared
  description: The Workflow API from Clarion, for workflow.
  name: Clarion Workflow API
  slug: clarion-workflow-api
artifact_total: 20
common:
- group: agent
  href: https://artifacts.apis.io/clarion/agentic-access/clarion-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/clarion-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/clarion/rules/clarion-rules.yml
  title: ''
  type: Spectral
  url: rules/clarion-rules.yml
- group: design
  href: https://artifacts.apis.io/clarion/json-ld/clarion-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/clarion-context.jsonld
- group: design
  href: https://artifacts.apis.io/clarion/vocabulary/clarion-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/clarion-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/clarion/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/clarion/data-model/clarion-data-model.yml
  title: ''
  type: DataModel
  url: data-model/clarion-data-model.yml
- group: auth
  href: https://artifacts.apis.io/clarion/authentication/clarion-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clarion-authentication.yml
- group: design
  href: https://artifacts.apis.io/clarion/errors/clarion-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/clarion-problem-types.yml
- group: design
  href: https://artifacts.apis.io/clarion/conformance/clarion-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clarion-conformance.yml
- group: agent
  href: https://artifacts.apis.io/clarion/llms/clarion-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clarion-llms.txt
- group: other
  href: https://artifacts.apis.io/clarion/a2a/clarion-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/clarion-a2a.yml
- group: agent
  href: https://artifacts.apis.io/clarion/well-known/clarion-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clarion-well-known.yml
- group: other
  href: https://artifacts.apis.io/clarion/hosts/clarion-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clarion-hosts.yml
- group: other
  href: https://artifacts.apis.io/clarion/vendors/clarion-vendors.yml
  title: ''
  type: Vendors
  url: vendors/clarion-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.clarionhealth.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.clarionhealth.com/terms-of-service
- group: operate
  title: ''
  type: StatusPage
  url: https://status.clarionhealth.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.clarionhealth.com/privacy-policy
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.clarionhealth.com/api-reference/introduction
- group: docs
  title: ''
  type: Documentation
  url: https://docs.clarionhealth.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.clarionhealth.com/introduction
- group: auth
  href: https://artifacts.apis.io/clarion/security/clarion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clarion-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.clarionhealth.com/
created: '2026-12-14'
description: Clarion is an AI-powered front office automation platform for medical practices. It learns practice rules, answers phones, books appointments, converts referrals, handles billing inquiries, and provides 24/7 patient support, reducing missed calls and lost revenue while streamlining scheduling, referrals, and patient engagement.
image: https://cdn.prod.website-files.com/672129b642cb0117f4c53944/697a16a3c51f57617cc9c0f7_clarion-web-share.png
json_schemas:
- name: BatchUploadRequest
  property_count: 4
  slug: clarion-batch-upload-request
- name: BatchUploadResponse
  property_count: 7
  slug: clarion-batch-upload-response
- name: Call
  property_count: 15
  slug: clarion-call
- name: FunctionTool
  property_count: 7
  slug: clarion-function-tool
- name: PatientMatchResult
  property_count: 0
  slug: clarion-patient-match-result
- name: Sequence
  property_count: 17
  slug: clarion-sequence
jsonld:
- class_count: 40
  name: Clarion Context
  property_count: 125
  slug: clarion-context
layout: provider
modified: '2026-12-14'
name: Clarion
nav: Providers
network: true
overview: 'Clarion publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Call API, Eligibility API, Health API, and 5 more. Tagged areas include Company, Artificial Intelligence, Healthcare, Automation, and Front Office.


  The Clarion catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Clarion''s developer surface includes authentication, getting-started guide, documentation, API reference, and 19 more developer resources.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Clarion API Rules
  rule_count: 41
  severity_counts:
    error: 34
    hint: 0
    info: 2
    warn: 5
  slug: clarion-rules
score:
  band: developing
  composite: 42.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.2
      facet: regulatory
      mean: 12.1
      score: 20.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.6
  coverage:
    artifact_dirs: 21
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 69.4
    developer_ergonomics: 41.3
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 42.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 20.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Clarion Authentication
  slug: clarion-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Clarion Domain Security
  slug: clarion-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: clarion-tool-management
  slug: clarion-tool-management
  url: https://artifacts.apis.io/clarion/skills/clarion-tool-management.md
slug: clarion
tags:
- Company
- Artificial Intelligence
- Healthcare
- Automation
- Front Office
website: https://www.clarionhealth.com/
---
