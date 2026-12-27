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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 17.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Rawa provides AI‑powered content intelligence platform APIs for enterprise marketing teams.
  name: Rawa API
  slug: rawa-api
- description: 'Orchestrator API API: 81 operations.'
  name: Orchestrator API API
  slug: orchestrator-api-api
artifact_total: 12
asyncapis:
- description: ''
  name: Rawa Ai Webhooks
  slug: rawa-ai-webhooks
common:
- group: design
  href: https://artifacts.apis.io/rawa-ai/rules/rawa-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/rawa-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/rawa-ai/json-ld/rawa-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rawa-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/rawa-ai/vocabulary/rawa-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rawa-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/rawa-ai/asyncapi/rawa-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/rawa-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/rawa-ai/data-model/rawa-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rawa-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/rawa-ai/errors/rawa-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rawa-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rawa-ai/conformance/rawa-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rawa-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rawa-ai/llms/rawa-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rawa-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/rawa-ai/well-known/rawa-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rawa-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/rawa-ai/hosts/rawa-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rawa-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/rawa-ai/vendors/rawa-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rawa-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rawa.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rawa.ai/privacy/
- group: company
  title: ''
  type: Blog
  url: https://rawa.ai/blog/
- group: auth
  href: https://artifacts.apis.io/rawa-ai/security/rawa-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rawa-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rawa.ai/
coverage:
  checked: '2026-11-23'
  detail: 'OpenAPI spec at https://api.rawa.ai/openapi.json does not appear to belong to Rawa, lacking Rawa branding in title or servers. '
  evidence:
  - status: 200
    url: https://api.rawa.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: Rawa is an AI‑powered content intelligence platform for enterprise marketing teams. It unifies planning, creation, and performance, enabling brands to make each campaign smarter by reusing insights, assets, and data. Rawa offers tools such as social audit, planning intelligence, creation studio, and publishing‑learning to streamline workflows and improve ROI across industries like fashion, finance, healthcare, and automotive.
image: https://rawa.ai/og-default.png
json_schemas:
- name: AdIntelligenceSyncInputAPI
  property_count: 9
  slug: rawa-ai-ad-intelligence-sync-input-api
- name: GeminiOmniFlashWorkflowInputAPI
  property_count: 14
  slug: rawa-ai-gemini-omni-flash-workflow-input-api
- name: GptImage25ResizeWorkflowInputAPI
  property_count: 11
  slug: rawa-ai-gpt-image25-resize-workflow-input-api
- name: GraphicsAgentWorkflowInputAPI
  property_count: 22
  slug: rawa-ai-graphics-agent-workflow-input-api
- name: HalaxImageWorkflowInputAPI
  property_count: 14
  slug: rawa-ai-halax-image-workflow-input-api
- name: SeedDance25WorkflowInputAPI
  property_count: 13
  slug: rawa-ai-seed-dance25-workflow-input-api
jsonld:
- class_count: 120
  name: Rawa Ai Context
  property_count: 397
  slug: rawa-ai-context
layout: provider
modified: '2026-11-22'
name: Rawa
nav: Providers
network: true
overview: 'Rawa publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Orchestrator API API, and 1 more. Tagged areas include Artificial Intelligence, Marketing, Enterprise, Content, and Platform.


  The Rawa catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Rawa''s developer surface includes engineering blog and 15 more developer resources.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Rawa API Rules
  rule_count: 50
  severity_counts:
    error: 33
    hint: 0
    info: 2
    warn: 15
  slug: rawa-ai-rules
score:
  band: thin
  composite: 29.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.03
      facet: regulatory
      mean: 15.1
      score: 15.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.4
  coverage:
    artifact_dirs: 20
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 64.9
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.4
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Rawa Domain Security
  slug: rawa-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: rawa-ai
tags:
- Artificial Intelligence
- Marketing
- Enterprise
- Content
- Platform
website: https://rawa.ai/
---
