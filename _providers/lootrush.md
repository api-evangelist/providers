---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: LootRush Agentic Access
  operation_count: 5
  slug: lootrush-agentic-access
  summary_line: 5 operations · 2 acting
api_count: 1
apis:
- baseURL: https://third-party.lootrush.com
  baseurl_source: declared
  description: The Connect API from LootRush — 1 operation(s) for connect.
  name: LootRush Connect API
  slug: lootrush-connect-api
- baseURL: https://third-party.lootrush.com
  baseurl_source: declared
  description: The History API from LootRush — 1 operation(s) for history.
  name: LootRush History API
  slug: lootrush-history-api
- baseURL: https://third-party.lootrush.com
  baseurl_source: declared
  description: The MCP API from LootRush — 1 operation(s) for mcp.
  name: LootRush MCP API
  slug: lootrush-mcp-api
- baseURL: https://third-party.lootrush.com
  baseurl_source: declared
  description: The Withdrawals API from LootRush — 2 operation(s) for withdrawals.
  name: LootRush Withdrawals API
  slug: lootrush-withdrawals-api
artifact_total: 16
collections:
- collection_type: open
  name: LootRush Partner Connect API
  slug: open-lootrush-connect-api
- collection_type: open
  name: LootRush Partner Connect History API
  slug: open-lootrush-history-api
- collection_type: open
  name: LootRush Partner Connect MCP API
  slug: open-lootrush-mcp-api
- collection_type: open
  name: LootRush Partner Connect Withdrawals API
  slug: open-lootrush-withdrawals-api
common:
- group: company
  title: ''
  type: Website
  url: https://www.lootrush.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.lootrush.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.lootrush.com/api-reference/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.lootrush.com/index.md
- group: operate
  title: ''
  type: Support
  url: mailto:support@lootrush.com
- group: agent
  href: https://artifacts.apis.io/lootrush/llms/lootrush-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lootrush-llms.txt
- group: agent
  href: https://artifacts.apis.io/lootrush/mcp/lootrush-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lootrush-mcp.yml
- group: auth
  href: https://artifacts.apis.io/lootrush/authentication/lootrush-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lootrush-authentication.yml
- group: agent
  href: https://artifacts.apis.io/lootrush/agentic-access/lootrush-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lootrush-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/lootrush/conventions/lootrush-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lootrush-conventions.yml
- group: design
  href: https://artifacts.apis.io/lootrush/errors/lootrush-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lootrush-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/lootrush/rate-limits/lootrush-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lootrush-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/lootrush/lifecycle/lootrush-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lootrush-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/lootrush/conformance/lootrush-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lootrush-conformance.yml
- group: design
  href: https://artifacts.apis.io/lootrush/data-model/lootrush-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lootrush-data-model.yml
- group: auth
  href: https://artifacts.apis.io/lootrush/security/lootrush-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lootrush-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/lootrush/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/lootrush/overlays/lootrush-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/lootrush-openapi-overlay.yaml
created: '2026-07-17'
description: 'LootRush is a gaming and crypto platform (backed by Paradigm) that publishes a Partner API for marketplace integrations: initiating and tracking on-chain cryptocurrency withdrawals, querying a user''s transaction and activity history, and OAuth-style consented access to user data via a Connect API. LootRush also runs a published, read-only Model Context Protocol (MCP) server at mcp.lootrush.com that lets an AI assistant read the key-holder''s own balance, cards, card transactions, and account history — every call scoped to the API key''s user. Authentication is per-user bearer tokens (Withdraw, History, MCP) and integration API keys (Connect).'
layout: provider
mcp_servers:
- description: Streamable HTTP (JSON-RPC 2.0), stateless — one request, one response. POST only.
  name: LootRush MCP Server
  slug: lootrush
modified: '2026-07-20'
name: LootRush
nav: Providers
network: true
overview: 'LootRush publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Connect API, History API, MCP API, and 1 more. Tagged areas include Company, Gaming, Cryptocurrency, Payments, and Withdrawals.


  The LootRush catalog on APIs.io includes 1 Spectral governance ruleset.


  LootRush''s developer surface includes documentation, API reference, getting-started guide, support, authentication, and 13 more developer resources.'
random_paper: 16
rate_limits:
- limit_count: 2
  name: LootRush Rate Limits
  slug: lootrush-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: LootRush API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: lootrush-rules
score:
  band: thin
  composite: 33.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 19.5
      score: 11.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.41
  coverage:
    artifact_dirs: 21
    catalog_earned: 47.5
    catalog_earned_first_party: 8.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 57.3
    developer_ergonomics: 45.9
    discoverability: 71.7
    operational_transparency: 19.0
  previous_composite: 33.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 11.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lootrush/lootrush-2026-07-25T225545.png
security:
- kind: authentication
  name: LootRush Authentication
  slug: lootrush-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: LootRush Domain Security
  slug: lootrush-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Create and track a LootRush crypto withdrawal
  slug: lootrush-create-withdrawal
  url: https://artifacts.apis.io/lootrush/skills/lootrush-create-withdrawal.md
- name: Read a LootRush account over MCP
  slug: lootrush-read-account-via-mcp
  url: https://artifacts.apis.io/lootrush/skills/lootrush-read-account-via-mcp.md
slug: lootrush
tags:
- Company
- Gaming
- Cryptocurrency
- Payments
- Withdrawals
- MCP
website: https://www.lootrush.com
---
