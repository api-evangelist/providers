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
    operation_distinctiveness: distinct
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
  score: 16.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://inferenceindex-skills-25534459979.us-east4.run.app/v1
  baseurl_source: declared
  description: InferenceIndex API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-26); not the provider's own document.
  name: InferenceIndex API
  slug: inferenceindex-com-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/inferenceindex-com/capabilities/inferenceindex-com-capability-edges.yml
  title: InferenceIndex Business Capability Map
  type: CapabilityMap
  url: capabilities/inferenceindex-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/inferenceindex-com/rules/inferenceindex-com-rules.yml
  title: ''
  type: Spectral
  url: rules/inferenceindex-com-rules.yml
- group: design
  href: https://artifacts.apis.io/inferenceindex-com/json-ld/inferenceindex-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/inferenceindex-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/inferenceindex-com/vocabulary/inferenceindex-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/inferenceindex-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/inferenceindex-com/data-model/inferenceindex-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/inferenceindex-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/inferenceindex-com/conformance/inferenceindex-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/inferenceindex-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/inferenceindex-com/llms/inferenceindex-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/inferenceindex-com-llms.txt
- group: other
  href: https://artifacts.apis.io/inferenceindex-com/hosts/inferenceindex-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/inferenceindex-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/inferenceindex-com/vendors/inferenceindex-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/inferenceindex-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://inferenceindex.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://inferenceindex.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://inferenceindex.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://inferenceindex.com/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://inferenceindex.com/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/inferenceindex-com/security/inferenceindex-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inferenceindex-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://inferenceindex.com
- group: docs
  title: OpenAPI (provider-hosted)
  type: Documentation
  url: https://inferenceindex.com/docs
coverage:
  checked: '2026-11-26'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://inferenceindex.com/docs/api-reference
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: InferenceIndex offers compiled agent models that enable AI assistants and AI agents to learn a workflow once and then execute similar jobs quickly and at lower cost. The service provides private, customizable models that can be hosted by InferenceIndex or run on the customer’s own hardware, with confidence gating and auditability for production use.
image: https://inferenceindex.com/og.png
json_schemas:
- name: GetV1PlansPlnResponse
  property_count: 11
  slug: inferenceindex-com-get-v1-plans-pln-response
- name: GetV1SkillsIdResponse
  property_count: 4
  slug: inferenceindex-com-get-v1-skills-id-response
- name: GetV1SkillsIdStepsResponse
  property_count: 4
  slug: inferenceindex-com-get-v1-skills-id-steps-response
- name: PostV1ChatCompletionsRequest
  property_count: 6
  slug: inferenceindex-com-post-v1-chat-completions-request
- name: PostV1ChatCompletionsResponse
  property_count: 7
  slug: inferenceindex-com-post-v1-chat-completions-response
- name: PostV1FeedbackRequest
  property_count: 4
  slug: inferenceindex-com-post-v1-feedback-request
jsonld:
- class_count: 17
  name: Inferenceindex Com Context
  property_count: 38
  slug: inferenceindex-com-context
layout: provider
modified: '2026-11-26'
name: InferenceIndex
nav: Providers
network: true
overview: 'InferenceIndex is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Agents, Private Models, Agentic Commerce, and Voice Agents.


  The InferenceIndex catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  InferenceIndex''s developer surface includes engineering blog, API reference, getting-started guide, documentation, and 13 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: InferenceIndex API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: inferenceindex-com-rules
score:
  band: emerging
  composite: 24.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.6
      facet: regulatory
      mean: 17.9
      score: 13.9
      weight: 0.15
    base: 25.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.67
  coverage:
    artifact_dirs: 19
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 30.2
    discoverability: 64.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.7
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
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 13.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/inferenceindex-com/inferenceindex-com-2026-12-08T220531.png
security:
- kind: domain-security
  name: InferenceIndex Domain Security
  slug: inferenceindex-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: inferenceindex-com
tags:
- AI Agents
- Private Models
- Agentic Commerce
- Voice Agents
website: https://inferenceindex.com
---
