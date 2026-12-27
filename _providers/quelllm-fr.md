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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    mcp_server: documented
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
  score: 18.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://quelllm.fr/api
  baseurl_source: declared
  description: Free public read-only JSON API of the QuelLLM catalog of self-hostable open-weight LLMs (VRAM needs, tokens/sec, licences), consumer GPUs and editorial best-LLM rankings, served as static JSON files w
  name: QuelLLM API
  slug: quelllm-fr-api
artifact_total: 9
common:
- group: build
  href: https://artifacts.apis.io/quelllm-fr/mcp/quelllm-fr-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/quelllm-fr-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/quelllm-fr/mcp/quelllm-fr-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/quelllm-fr-mcp.yml
- group: build
  href: https://artifacts.apis.io/quelllm-fr/packages/quelllm-fr-packages.yml
  title: ''
  type: SDKs
  url: packages/quelllm-fr-packages.yml
- group: build
  href: https://artifacts.apis.io/quelllm-fr/packages/quelllm-fr-packages.yml
  title: ''
  type: Packages
  url: packages/quelllm-fr-packages.yml
- group: agent
  href: https://artifacts.apis.io/quelllm-fr/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/quelllm-fr/rules/quelllm-fr-rules.yml
  title: ''
  type: Spectral
  url: rules/quelllm-fr-rules.yml
- group: design
  href: https://artifacts.apis.io/quelllm-fr/json-ld/quelllm-fr-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/quelllm-fr-context.jsonld
- group: design
  href: https://artifacts.apis.io/quelllm-fr/vocabulary/quelllm-fr-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/quelllm-fr-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/quelllm-fr/data-model/quelllm-fr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/quelllm-fr-data-model.yml
- group: design
  href: https://artifacts.apis.io/quelllm-fr/conformance/quelllm-fr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/quelllm-fr-conformance.yml
- group: agent
  href: https://artifacts.apis.io/quelllm-fr/llms/quelllm-fr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/quelllm-fr-llms.txt
- group: other
  href: https://artifacts.apis.io/quelllm-fr/hosts/quelllm-fr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/quelllm-fr-hosts.yml
- group: other
  href: https://artifacts.apis.io/quelllm-fr/vendors/quelllm-fr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/quelllm-fr-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://quelllm.fr/mentions-legales
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://quelllm.fr/politique-de-confidentialite
- group: auth
  href: https://artifacts.apis.io/quelllm-fr/security/quelllm-fr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quelllm-fr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://quelllm.fr
- group: docs
  title: ''
  type: Documentation
  url: https://quelllm.fr/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://quelllm.fr/guides
- group: operate
  title: ''
  type: Support
  url: https://quelllm.fr/contact
created: '2026-11-26'
description: QuelLLM provides a French-language platform for comparing and deploying open-weight large language models locally. It offers tools like a configurator, catalogue, cost calculator, and extensive guides to help users select, install, and run LLMs on personal hardware, emphasizing privacy and self‑hosting.
image: https://quelllm.fr/og/social/cd3c482ef6142d4b8ec5.png
json_schemas:
- name: PostApiChatRequest
  property_count: 3
  slug: quelllm-fr-post-api-chat-request
- name: PostV1ModelsRequest
  property_count: 2
  slug: quelllm-fr-post-v1-models-request
jsonld:
- class_count: 2
  name: Quelllm Fr Context
  property_count: 3
  slug: quelllm-fr-context
layout: provider
mcp_servers:
- description: Official QuelLLM MCP server, linked from https://quelllm.fr/llms.txt ("serveur MCP officiel, 6 tools, install via pip -- consomme directement l'API publique"). Runs locally over stdio and reads the pu
  name: QuelLLM MCP Server
  slug: quelllm-mcp
modified: '2026-12-06'
name: QuelLLM
nav: Providers
network: true
overview: 'QuelLLM is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include LLM, Local AI, AI Kits, RAG, and Open Source.


  The QuelLLM catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  QuelLLM''s developer surface includes documentation, getting-started guide, support, and 17 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: QuelLLM API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: quelllm-fr-rules
score:
  band: emerging
  composite: 24.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 24.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.4
  coverage:
    artifact_dirs: 18
    catalog_earned: 47.8
    catalog_earned_first_party: 0.0
    catalog_gap: 67.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 15.9
    developer_ergonomics: 34.3
    discoverability: 71.7
    operational_transparency: 4.8
  previous_composite: 24.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: QuelLLM Domain Security
  slug: quelllm-fr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: quelllm-fr-get-best-llm-and-chat
  slug: quelllm-fr-get-best-llm-and-chat
  url: https://artifacts.apis.io/quelllm-fr/skills/quelllm-fr-get-best-llm-and-chat.md
- name: quelllm-fr-pick-local-llm
  slug: quelllm-fr-pick-local-llm
  url: https://artifacts.apis.io/quelllm-fr/skills/quelllm-fr-pick-local-llm.md
slug: quelllm-fr
tags:
- LLM
- Local AI
- AI Kits
- RAG
- Open Source
- Hardware guides
website: https://quelllm.fr
---
