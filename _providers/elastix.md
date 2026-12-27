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
  score: 28.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Elastix Agentic Access
  operation_count: 4
  slug: elastix-agentic-access
  summary_line: 4 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.elastix.ai
  baseurl_source: declared
  description: Liveness and readiness probes for the service.
  name: Elastix Health API
  slug: elastix-health-api
- baseURL: https://api.elastix.ai
  baseurl_source: declared
  description: Discover the models available to your key.
  name: Elastix Models API
  slug: elastix-models-api
- baseURL: https://api.elastix.ai
  baseurl_source: declared
  description: Generate model completions for a chat conversation.
  name: Elastix Chat Completions API
  slug: elastix-chat-completions-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/elastix/capabilities/elastix-capability-edges.yml
  title: Elastix Business Capability Map
  type: CapabilityMap
  url: capabilities/elastix-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/elastix/agentic-access/elastix-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/elastix-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/elastix/rules/elastix-rules.yml
  title: ''
  type: Spectral
  url: rules/elastix-rules.yml
- group: design
  href: https://artifacts.apis.io/elastix/json-ld/elastix-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/elastix-context.jsonld
- group: design
  href: https://artifacts.apis.io/elastix/vocabulary/elastix-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/elastix-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/elastix/data-model/elastix-data-model.yml
  title: ''
  type: DataModel
  url: data-model/elastix-data-model.yml
- group: design
  href: https://artifacts.apis.io/elastix/errors/elastix-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/elastix-problem-types.yml
- group: design
  href: https://artifacts.apis.io/elastix/conformance/elastix-conformance.yml
  title: ''
  type: Conformance
  url: conformance/elastix-conformance.yml
- group: other
  href: https://artifacts.apis.io/elastix/hosts/elastix-hosts.yml
  title: ''
  type: Hosts
  url: hosts/elastix-hosts.yml
- group: other
  href: https://artifacts.apis.io/elastix/vendors/elastix-vendors.yml
  title: ''
  type: Vendors
  url: vendors/elastix-vendors.yml
- group: auth
  href: https://artifacts.apis.io/elastix/security/elastix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elastix-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/elastix/authentication/elastix-authentication.yml
  title: ''
  type: Authentication
  url: authentication/elastix-authentication.yml
created: '2026-11-29'
description: Elastix is a unified communications and VoIP PBX solution originally developed as an open‑source project. It provides call handling, voicemail, fax, and instant messaging integration, and was later acquired by 3CX, which now offers Elastix as part of its enterprise phone system portfolio. The platform supports on‑premise and cloud deployments, integrates with popular CRM and contact‑center tools, and includes AI‑driven features such as speech‑to‑text and virtual assistants.
json_schemas:
- name: ChatCompletionChunk
  property_count: 6
  slug: elastix-chat-completion-chunk
- name: ChatCompletion
  property_count: 6
  slug: elastix-chat-completion
- name: CreateChatCompletionRequest
  property_count: 21
  slug: elastix-create-chat-completion-request
- name: ModelList
  property_count: 2
  slug: elastix-model-list
- name: ReadinessStatus
  property_count: 2
  slug: elastix-readiness-status
jsonld:
- class_count: 12
  name: Elastix Context
  property_count: 40
  slug: elastix-context
layout: provider
modified: '2026-11-29'
name: Elastix
nav: Providers
network: true
overview: 'Elastix publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Health API, Models API, and Chat Completions API. Tagged areas include Company.


  The Elastix catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Elastix''s developer surface includes authentication and 11 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Elastix API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: elastix-rules
score:
  band: thin
  composite: 28.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.07
  coverage:
    artifact_dirs: 18
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 76.1
    developer_ergonomics: 11.6
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Elastix Authentication
  slug: elastix-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Elastix Domain Security
  slug: elastix-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: elastix
tags:
- Company
---
