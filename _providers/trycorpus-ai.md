---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: flavored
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://cloud.trycorpus.ai
  baseurl_source: declared
  description: corpusAI API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-27); not the provider's own document.
  name: corpusAI API
  slug: trycorpus-ai-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/trycorpus-ai/plans/trycorpus-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trycorpus-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/trycorpus-ai/rules/trycorpus-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/trycorpus-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/trycorpus-ai/json-ld/trycorpus-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/trycorpus-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/trycorpus-ai/vocabulary/trycorpus-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trycorpus-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/trycorpus-ai/data-model/trycorpus-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/trycorpus-ai-data-model.yml
- group: auth
  href: https://artifacts.apis.io/trycorpus-ai/security/trycorpus-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/trycorpus-ai-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/trycorpus-ai/conformance/trycorpus-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trycorpus-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/trycorpus-ai/llms/trycorpus-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trycorpus-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/trycorpus-ai/a2a/trycorpus-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/trycorpus-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/trycorpus-ai/mcp/trycorpus-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/trycorpus-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/trycorpus-ai/well-known/trycorpus-ai-trycorpus-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/trycorpus-ai-trycorpus-security.txt
- group: auth
  href: https://artifacts.apis.io/trycorpus-ai/well-known/trycorpus-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/trycorpus-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/trycorpus-ai/well-known/trycorpus-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trycorpus-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/trycorpus-ai/hosts/trycorpus-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trycorpus-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/trycorpus-ai/vendors/trycorpus-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trycorpus-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/trycorpus-ai/security/trycorpus-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/trycorpus-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/trycorpus-ai/security/trycorpus-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trycorpus-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.trycorpus.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.trycorpus.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://cloud.trycorpus.ai/openapi.json
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.trycorpus.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trycorpus.ai/privacy
created: '2026-11-27'
description: corpusAI provides permanently funded compute for developers. It lets you fund a service with a one‑time USDC deposit, which earns yield to cover ongoing cloud costs. The platform builds services from GitHub repos, redeploys on each push, and offers API‑driven pricing for compute, GPU and LLM token usage. It targets autonomous agents, RPC nodes, oracles, and other always‑on workloads, aiming to eliminate the need for continuous funding streams.
image: https://www.trycorpus.ai/og.jpg
json_schemas:
- name: GetV1AzureEvictionResponse
  property_count: 1
  slug: trycorpus-ai-get-v1-azure-eviction-response
- name: GetV1GpuModelsResponse
  property_count: 1
  slug: trycorpus-ai-get-v1-gpu-models-response
- name: GetV1GpuQuotesResponse
  property_count: 1
  slug: trycorpus-ai-get-v1-gpu-quotes-response
- name: GetV1OndemandResponse
  property_count: 1
  slug: trycorpus-ai-get-v1-ondemand-response
- name: GetV1OndemandSnapshotResponse
  property_count: 1
  slug: trycorpus-ai-get-v1-ondemand-snapshot-response
- name: GetV1ReservedResponse
  property_count: 1
  slug: trycorpus-ai-get-v1-reserved-response
jsonld:
- class_count: 29
  name: Trycorpus Ai Context
  property_count: 22
  slug: trycorpus-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at cloud.trycorpus.ai.
  name: corpusAI MCP Server
  slug: trycorpus-ai-mcp-yml
modified: '2026-11-27'
name: corpusAI
nav: Providers
network: true
overview: 'corpusAI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Compute, Funding, Cloud, and GPU.


  The corpusAI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  corpusAI''s developer surface includes documentation, API reference, and 20 more developer resources.'
plans:
- name: corpusAI Plans Pricing
  plan_count: 2
  slug: trycorpus-ai-plans-pricing
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: corpusAI API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: trycorpus-ai-rules
score:
  band: thin
  composite: 31.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    base: 29.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.24
  coverage:
    artifact_dirs: 18
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 16.3
    discoverability: 85.0
    operational_transparency: 9.5
  previous_composite: 31.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: corpusAI Domain Security
  slug: trycorpus-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: corpusAI Vulnerability Disclosure
  slug: trycorpus-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: trycorpus-ai
tags:
- Company
- Compute
- Funding
- Cloud
- GPU
- LLM
website: https://www.trycorpus.ai/
---
