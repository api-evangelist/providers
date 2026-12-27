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
    agent_card: conformant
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 54.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 253
  human_in_the_loop: 9
  name: Fine Structure Agentic Access
  operation_count: 372
  slug: finestructure-ai-agentic-access
  summary_line: 372 operations · 253 acting · 9 human-in-the-loop
api_count: 1
apis:
- baseURL: https://finestructure.ai
  baseurl_source: declared
  description: Generic call-by-name REST bridge
  name: Fine Structure Bridge API
  slug: finestructure-ai-bridge-api
- baseURL: https://finestructure.ai
  baseurl_source: declared
  description: Unauthenticated discovery and health endpoints
  name: Fine Structure Discovery API
  slug: finestructure-ai-discovery-api
- baseURL: https://finestructure.ai
  baseurl_source: declared
  description: Model Context Protocol (JSON-RPC 2.0)
  name: Fine Structure MCP API
  slug: finestructure-ai-mcp-api
- baseURL: https://finestructure.ai
  baseurl_source: declared
  description: Per-tool REST operations (one per Fine Structure tool)
  name: Fine Structure Tools API
  slug: finestructure-ai-tools-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/finestructure-ai/capabilities/finestructure-ai-capability-edges.yml
  title: Fine Structure Business Capability Map
  type: CapabilityMap
  url: capabilities/finestructure-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/finestructure-ai/agentic-access/finestructure-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/finestructure-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/finestructure-ai/rules/finestructure-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/finestructure-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/finestructure-ai/json-ld/finestructure-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/finestructure-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/finestructure-ai/vocabulary/finestructure-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/finestructure-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/finestructure-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/finestructure-ai/data-model/finestructure-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/finestructure-ai-data-model.yml
- group: auth
  href: https://artifacts.apis.io/finestructure-ai/authentication/finestructure-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/finestructure-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/finestructure-ai/errors/finestructure-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/finestructure-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/finestructure-ai/conformance/finestructure-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/finestructure-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/finestructure-ai/llms/finestructure-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/finestructure-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/finestructure-ai/a2a/finestructure-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/finestructure-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/finestructure-ai/well-known/finestructure-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/finestructure-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/finestructure-ai/hosts/finestructure-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/finestructure-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/finestructure-ai/vendors/finestructure-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/finestructure-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://finestructure.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://finestructure.ai/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://finestructure.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://finestructure.ai/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://finestructure.ai/docs/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.finestructure.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://finestructure.ai/docs
- group: auth
  href: https://artifacts.apis.io/finestructure-ai/security/finestructure-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/finestructure-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://finestructure.ai/
created: '2026-11-08'
description: Fine Structure builds your systems, commands autonomous AI agent teams, and gives your business a brain over all your data. It offers full apps, automation, and integrations from one prompt, enabling developers to create software by describing desired outcomes. The platform provides a unified API for building, running, and managing AI-driven workflows across data sources, with support for custom agents, scaling, and monitoring.
image: https://finestructure.ai/og-image.png
json_schemas:
- name: Agent
  property_count: 0
  slug: finestructure-ai-agent
- name: JsonRpcRequest
  property_count: 4
  slug: finestructure-ai-json-rpc-request
- name: Outcome
  property_count: 0
  slug: finestructure-ai-outcome
- name: Speech
  property_count: 0
  slug: finestructure-ai-speech
- name: ToolResult
  property_count: 3
  slug: finestructure-ai-tool-result
- name: Variant
  property_count: 0
  slug: finestructure-ai-variant
- name: Window
  property_count: 0
  slug: finestructure-ai-window
jsonld:
- class_count: 3
  name: Finestructure Ai Context
  property_count: 8
  slug: finestructure-ai-context
layout: provider
modified: '2026-11-08'
name: Fine Structure
nav: Providers
network: true
overview: 'Fine Structure publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Bridge API, Discovery API, MCP API, and 1 more. Tagged areas include Artificial Intelligence, Automation, Platform, Integration, and Business.


  The Fine Structure catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Fine Structure''s developer surface includes authentication, support, pricing, getting-started guide, documentation, API reference, and 18 more developer resources.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Fine Structure API Rules
  rule_count: 68
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 8
  slug: finestructure-ai-rules
score:
  band: developing
  composite: 42.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 39.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.61
  coverage:
    artifact_dirs: 22
    catalog_earned: 56.8
    catalog_earned_first_party: 0.0
    catalog_gap: 58.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 66.0
    developer_ergonomics: 34.3
    discoverability: 83.9
    operational_transparency: 0.0
  previous_composite: 42.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
security:
- kind: authentication
  name: Fine Structure Authentication
  slug: finestructure-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Fine Structure Domain Security
  slug: finestructure-ai-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: finestructure-ai-create-and-publish-app
  slug: finestructure-ai-create-and-publish-app
  url: https://artifacts.apis.io/finestructure-ai/skills/finestructure-ai-create-and-publish-app.md
slug: finestructure-ai
tags:
- Artificial Intelligence
- Automation
- Platform
- Integration
- Business
website: https://finestructure.ai/
---
