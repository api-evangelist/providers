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
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Algo Trader Tools Agentic Access
  operation_count: 16
  slug: algotradertools-agentic-access
  summary_line: 16 operations · 9 acting
api_count: 1
apis:
- baseURL: https://api.algotradertools.com
  baseurl_source: declared
  description: MetaTrader 4 and 5 accounts, each running in its own hosted terminal.
  name: Algo Trader Tools Accounts API
  slug: algotradertools-accounts-api
- baseURL: https://api.algotradertools.com
  baseurl_source: declared
  description: A master account and the followers that copy it.
  name: Algo Trader Tools Copiers API
  slug: algotradertools-copiers-api
- baseURL: https://api.algotradertools.com
  baseurl_source: declared
  description: What the copier engine did on each follower, kept for 90 days.
  name: Algo Trader Tools Copy events API
  slug: algotradertools-copy-events-api
- baseURL: https://api.algotradertools.com
  baseurl_source: declared
  description: Accounts that copy a copier's master, each with its own rules.
  name: Algo Trader Tools Followers API
  slug: algotradertools-followers-api
artifact_total: 20
common:
- group: agent
  href: https://artifacts.apis.io/algotradertools/agentic-access/algotradertools-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/algotradertools-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/algotradertools/rules/algotradertools-rules.yml
  title: ''
  type: Spectral
  url: rules/algotradertools-rules.yml
- group: design
  href: https://artifacts.apis.io/algotradertools/json-ld/algotradertools-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/algotradertools-context.jsonld
- group: design
  href: https://artifacts.apis.io/algotradertools/vocabulary/algotradertools-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/algotradertools-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/algotradertools/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/algotradertools/data-model/algotradertools-data-model.yml
  title: ''
  type: DataModel
  url: data-model/algotradertools-data-model.yml
- group: design
  href: https://artifacts.apis.io/algotradertools/conventions/algotradertools-conventions.yml
  title: ''
  type: Conventions
  url: conventions/algotradertools-conventions.yml
- group: auth
  href: https://artifacts.apis.io/algotradertools/authentication/algotradertools-authentication.yml
  title: ''
  type: Authentication
  url: authentication/algotradertools-authentication.yml
- group: design
  href: https://artifacts.apis.io/algotradertools/errors/algotradertools-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/algotradertools-problem-types.yml
- group: design
  href: https://artifacts.apis.io/algotradertools/conformance/algotradertools-conformance.yml
  title: ''
  type: Conformance
  url: conformance/algotradertools-conformance.yml
- group: agent
  href: https://artifacts.apis.io/algotradertools/llms/algotradertools-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/algotradertools-llms.txt
- group: build
  href: https://artifacts.apis.io/algotradertools/mcp/algotradertools-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/algotradertools-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/algotradertools/mcp/algotradertools-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/algotradertools-mcp.yml
- group: other
  href: https://artifacts.apis.io/algotradertools/hosts/algotradertools-hosts.yml
  title: ''
  type: Hosts
  url: hosts/algotradertools-hosts.yml
- group: other
  href: https://artifacts.apis.io/algotradertools/vendors/algotradertools-vendors.yml
  title: ''
  type: Vendors
  url: vendors/algotradertools-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.algotradertools.com/
- group: auth
  href: https://artifacts.apis.io/algotradertools/security/algotradertools-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/algotradertools-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://algotradertools.com
- group: docs
  title: ''
  type: Documentation
  url: https://algotradertools.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://algotradertools.com/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://algotradertools.com/docs/quickstart
- group: commercial
  title: ''
  type: TermsOfService
  url: https://algotradertools.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://algotradertools.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://app.algotradertools.com/login
- group: start
  title: ''
  type: SignUp
  url: https://app.algotradertools.com/signup
created: '2026-11-08'
description: Algo Trader Tools provides a cloud-based trade copier service that synchronizes trades between MetaTrader 4 and MetaTrader 5 accounts. Users can connect multiple MT4/MT5 accounts, set custom lot sizing, symbols, and trading hours, and have trades automatically replicated across all linked accounts. The platform also offers tools for account monitoring, equity guard risk limits, and public strategy pages. It exposes a REST API for programmatic control of copiers, accounts, and events, secured with API keys and scoped permissions.
image: https://algotradertools.com/og.png
json_schemas:
- name: Account
  property_count: 17
  slug: algotradertools-account
- name: AddFollower
  property_count: 18
  slug: algotradertools-add-follower
- name: ConnectAccount
  property_count: 10
  slug: algotradertools-connect-account
- name: CopyEventList
  property_count: 4
  slug: algotradertools-copy-event-list
- name: Follower
  property_count: 26
  slug: algotradertools-follower
- name: ReconnectAccount
  property_count: 6
  slug: algotradertools-reconnect-account
- name: UpdateFollower
  property_count: 17
  slug: algotradertools-update-follower
jsonld:
- class_count: 19
  name: Algotradertools Context
  property_count: 84
  slug: algotradertools-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.algotradertools.com requiring an API key.
  name: Algo Trader Tools MCP Server
  slug: algotradertools-mcp-yml
modified: '2026-11-08'
name: Algo Trader Tools
nav: Providers
network: true
overview: 'Algo Trader Tools publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Accounts API, Copiers API, Copy events API, and 1 more. Tagged areas include Trading, Cloud, Meta Trader, Copy Trading, and Finance.


  The Algo Trader Tools catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Algo Trader Tools'' developer surface includes authentication, documentation, API reference, getting-started guide, support, signup flow, and 19 more developer resources.'
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Algo Trader Tools API Rules
  rule_count: 58
  severity_counts:
    error: 54
    hint: 0
    info: 2
    warn: 2
  slug: algotradertools-rules
score:
  band: developing
  composite: 42.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 20.6
      score: 18.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.86
  coverage:
    artifact_dirs: 22
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 80.7
    developer_ergonomics: 41.3
    discoverability: 75.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.9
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
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 18.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/algotradertools/algotradertools-2026-12-08T191930.png
security:
- kind: authentication
  name: Algo Trader Tools Authentication
  slug: algotradertools-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Algo Trader Tools Domain Security
  slug: algotradertools-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: algotradertools-connect-account
  slug: algotradertools-connect-account
  url: https://artifacts.apis.io/algotradertools/skills/algotradertools-connect-account.md
- name: algotradertools-copier-create-and-retrieve
  slug: algotradertools-copier-create-and-retrieve
  url: https://artifacts.apis.io/algotradertools/skills/algotradertools-copier-create-and-retrieve.md
- name: algotradertools-manage-followers
  slug: algotradertools-manage-followers
  url: https://artifacts.apis.io/algotradertools/skills/algotradertools-manage-followers.md
slug: algotradertools
tags:
- Trading
- Cloud
- Meta Trader
- Copy Trading
- Finance
website: https://algotradertools.com
---
