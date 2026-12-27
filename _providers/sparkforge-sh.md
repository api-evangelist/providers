---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    mcp_registry_listing: listed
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
  score: 18.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Utility APIs for AI agents covering image generation, video creation, text-to-speech, crypto data, web scraping, and more.
  name: SparkForge API
  slug: sparkforge-api
- description: 'SparkForge API as documented publicly: 29 operations. Contract generated from the documentation by API Evangelist (2026-11-25); not the provider''s own document.'
  name: SparkForge API
  slug: sparkforge-sh-api
artifact_total: 13
common:
- group: design
  href: https://artifacts.apis.io/sparkforge-sh/rules/sparkforge-sh-rules.yml
  title: ''
  type: Spectral
  url: rules/sparkforge-sh-rules.yml
- group: design
  href: https://artifacts.apis.io/sparkforge-sh/json-ld/sparkforge-sh-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sparkforge-sh-context.jsonld
- group: design
  href: https://artifacts.apis.io/sparkforge-sh/vocabulary/sparkforge-sh-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sparkforge-sh-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sparkforge-sh/data-model/sparkforge-sh-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sparkforge-sh-data-model.yml
- group: auth
  href: https://artifacts.apis.io/sparkforge-sh/authentication/sparkforge-sh-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sparkforge-sh-authentication.yml
- group: design
  href: https://artifacts.apis.io/sparkforge-sh/conformance/sparkforge-sh-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sparkforge-sh-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sparkforge-sh/llms/sparkforge-sh-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sparkforge-sh-llms.txt
- group: other
  href: https://artifacts.apis.io/sparkforge-sh/hosts/sparkforge-sh-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sparkforge-sh-hosts.yml
- group: other
  href: https://artifacts.apis.io/sparkforge-sh/vendors/sparkforge-sh-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sparkforge-sh-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sparkforge-sh/security/sparkforge-sh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sparkforge-sh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sparkforge.sh/
- group: docs
  title: ''
  type: Documentation
  url: https://sparkforge.sh/docs
- group: company
  title: ''
  type: Blog
  url: https://sparkforge.sh/blog
- group: other
  title: ''
  type: AgentCard
  url: https://sparkforge.sh/.well-known/agent-card.json
- group: other
  title: ''
  type: A2ACard
  url: https://sparkforge.sh/.well-known/agent.json
- group: agent
  title: ''
  type: MCPServer
  url: https://sparkforge.sh/api/mcp
- group: other
  title: ''
  type: ServiceCatalog
  url: https://sparkforge.sh/api/models
coverage:
  checked: '2026-11-25'
  detail: Documentation pages list many endpoints but no OpenAPI or other machine‑readable contract is published.
  evidence:
  - status: 200
    url: https://sparkforge.sh/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: SparkForge provides a suite of 33 utility APIs for AI agents, enabling image generation, video creation, text-to-speech, crypto data, web scraping, and more. Users can access endpoints via free demo calls or pay per request with USDC on multiple blockchains. The platform emphasizes no API keys, accounts, or subscriptions, leveraging x402 payments and ERC‑8004 standards for seamless integration.
json_schemas:
- name: GetApiModelsResponse
  property_count: 2
  slug: sparkforge-sh-get-api-models-response
- name: PostApiCronResponse
  property_count: 6
  slug: sparkforge-sh-post-api-cron-response
- name: PostApiExtractRequest
  property_count: 3
  slug: sparkforge-sh-post-api-extract-request
- name: PostApiNotifyResponse
  property_count: 6
  slug: sparkforge-sh-post-api-notify-response
- name: PostApiStoreRequest
  property_count: 4
  slug: sparkforge-sh-post-api-store-request
- name: PostApiStoreResponse
  property_count: 6
  slug: sparkforge-sh-post-api-store-response
jsonld:
- class_count: 29
  name: Sparkforge Sh Context
  property_count: 45
  slug: sparkforge-sh-context
layout: provider
mcp_servers:
- description: ''
  name: SparkForge MCP Server
  slug: mcp
modified: '2026-11-25'
name: SparkForge
nav: Providers
network: true
overview: 'SparkForge is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Utilities, Payments, Blockchain, and No Auth.


  The SparkForge catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SparkForge''s developer surface includes authentication, documentation, engineering blog, and 14 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: SparkForge API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: sparkforge-sh-rules
score:
  band: emerging
  composite: 19.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.49
      facet: regulatory
      mean: 13.2
      score: 9.9
      weight: 0.15
    base: 20.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.72
  coverage:
    artifact_dirs: 19
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 23.3
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.7
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: SparkForge Authentication
  slug: sparkforge-sh-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SparkForge Domain Security
  slug: sparkforge-sh-domain-security
  summary_line: TLSv1.3 · HSTS
slug: sparkforge-sh
tags:
- Artificial Intelligence
- Utilities
- Payments
- Blockchain
- No Auth
website: https://sparkforge.sh/
---
