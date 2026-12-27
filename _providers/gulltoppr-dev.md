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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 1
  name: gulltoppr Agentic Access
  operation_count: 17
  slug: gulltoppr-dev-agentic-access
  summary_line: 17 operations · 4 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.gulltoppr.dev
  baseurl_source: declared
  description: The chains API from gulltoppr — 1 operation(s) for chains.
  name: gulltoppr Chains API
  slug: gulltoppr-dev-chains-api
- baseURL: https://api.gulltoppr.dev
  baseurl_source: declared
  description: The contracts API from gulltoppr — 3 operation(s) for contracts.
  name: gulltoppr Contracts API
  slug: gulltoppr-dev-contracts-api
- baseURL: https://api.gulltoppr.dev
  baseurl_source: declared
  description: The names API from gulltoppr — 2 operation(s) for names.
  name: gulltoppr Names API
  slug: gulltoppr-dev-names-api
- baseURL: https://api.gulltoppr.dev
  baseurl_source: declared
  description: The ops API from gulltoppr — 5 operation(s) for ops.
  name: gulltoppr Ops API
  slug: gulltoppr-dev-ops-api
- baseURL: https://api.gulltoppr.dev
  baseurl_source: declared
  description: The registry API from gulltoppr — 3 operation(s) for registry.
  name: gulltoppr Registry API
  slug: gulltoppr-dev-registry-api
- baseURL: https://api.gulltoppr.dev
  baseurl_source: declared
  description: The transactions API from gulltoppr — 3 operation(s) for transactions.
  name: gulltoppr Transactions API
  slug: gulltoppr-dev-transactions-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/gulltoppr-dev/capabilities/gulltoppr-dev-capability-edges.yml
  title: gulltoppr Business Capability Map
  type: CapabilityMap
  url: capabilities/gulltoppr-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/gulltoppr-dev/agentic-access/gulltoppr-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gulltoppr-dev-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/gulltoppr-dev/rules/gulltoppr-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/gulltoppr-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/gulltoppr-dev/json-ld/gulltoppr-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gulltoppr-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/gulltoppr-dev/vocabulary/gulltoppr-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gulltoppr-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/gulltoppr-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/gulltoppr-dev/data-model/gulltoppr-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gulltoppr-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/gulltoppr-dev/errors/gulltoppr-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gulltoppr-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gulltoppr-dev/conformance/gulltoppr-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gulltoppr-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gulltoppr-dev/llms/gulltoppr-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gulltoppr-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/gulltoppr-dev/hosts/gulltoppr-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gulltoppr-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/gulltoppr-dev/vendors/gulltoppr-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gulltoppr-dev-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://gulltoppr.dev/llms.txt
- group: auth
  href: https://artifacts.apis.io/gulltoppr-dev/security/gulltoppr-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gulltoppr-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gulltoppr.dev/
created: '2026-11-10'
description: gulltoppr provides a universal, safe, agent‑native interface to any EVM smart contract. It resolves ABIs, including unverified ones via decompilation, reads contract state, simulates interactions, and prepares non‑custodial transaction data. Built with TypeScript, viem, and Hono, it powers AI agents to interact with blockchain contracts across all EVM chains, offering a REST engine, MCP tools, and SDKs for seamless integration.
json_schemas:
- name: AbiResult
  property_count: 9
  slug: gulltoppr-dev-abi-result
- name: CompactAbiResult
  property_count: 9
  slug: gulltoppr-dev-compact-abi-result
- name: Discovery
  property_count: 12
  slug: gulltoppr-dev-discovery
- name: PreparedTx
  property_count: 7
  slug: gulltoppr-dev-prepared-tx
- name: SimulateBody
  property_count: 0
  slug: gulltoppr-dev-simulate-body
- name: Simulation
  property_count: 7
  slug: gulltoppr-dev-simulation
jsonld:
- class_count: 37
  name: Gulltoppr Dev Context
  property_count: 106
  slug: gulltoppr-dev-context
layout: provider
modified: '2026-11-10'
name: gulltoppr
nav: Providers
network: true
overview: 'gulltoppr publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Chains API, Contracts API, Names API, and 3 more. Tagged areas include Blockchain, Smart Contracts, Artificial Intelligence, and EVM.


  The gulltoppr catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  gulltoppr''s developer surface includes API reference and 14 more developer resources.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: gulltoppr API Rules
  rule_count: 51
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 6
  slug: gulltoppr-dev-rules
score:
  band: emerging
  composite: 23.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.62
      facet: regulatory
      mean: 15.1
      score: 4.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.7
  coverage:
    artifact_dirs: 20
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 62.3
    developer_ergonomics: 8.7
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/gulltoppr-dev/gulltoppr-dev-2026-12-08T213602.png
security:
- kind: domain-security
  name: gulltoppr Domain Security
  slug: gulltoppr-dev-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: gulltoppr-dev-contracts-read-data
  slug: gulltoppr-dev-contracts-read-data
  url: https://artifacts.apis.io/gulltoppr-dev/skills/gulltoppr-dev-contracts-read-data.md
slug: gulltoppr-dev
tags:
- Blockchain
- Smart Contracts
- Artificial Intelligence
- EVM
website: https://gulltoppr.dev/
---
