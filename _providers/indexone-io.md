---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 53.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 25
  human_in_the_loop: 4
  name: Index One Agentic Access
  operation_count: 41
  slug: indexone-io-agentic-access
  summary_line: 41 operations · 25 acting · 4 human-in-the-loop
api_count: 1
apis:
- description: Remote MCP server (streamable HTTP) that lets AI agents read the workflow operation catalog and examples, validate, run and backtest index workflows, deploy live indices, and read index values, holdin
  name: Index One MCP Server
  slug: indexone-mcp-server
- baseURL: https://api.indexone.io
  baseurl_source: declared
  description: Create, list and revoke the team's API Gateway keys. Keys carry the usage-plan rate limit.
  name: Index One API Keys API
  slug: indexone-io-api-keys-api
- baseURL: https://api.indexone.io
  baseurl_source: declared
  description: Cognito-backed sign-up, sign-in, token refresh and password reset. Signing up and signing in need no credentials; refreshing a token and resetting a password need the API key.
  name: Index One Authentication API
  slug: indexone-io-authentication-api
- baseURL: https://api.indexone.io
  baseurl_source: declared
  description: Historical simulation of an index definition. Launched with `POST /simulate` and polled with `GET /backtests/{backtest_id}`.
  name: Index One Backtests API
  slug: indexone-io-backtests-api
- baseURL: https://api.indexone.io
  baseurl_source: declared
  description: '`GET /query` is the generic read path for all workflow-plane data: values, holdings, weightings, universes and corporate actions.'
  name: Index One Data Query API
  slug: indexone-io-data-query-api
- baseURL: https://api.indexone.io
  baseurl_source: declared
  description: Team-owned tabular data (`dst_...`) stored as parquet in S3 and consumable from a workflow via the `load_dataset` operation.
  name: Index One Datasets API
  slug: indexone-io-datasets-api
- baseURL: https://api.indexone.io
  baseurl_source: declared
  description: 'Scheduled distribution of index data over email, webhook, SFTP, S3 or a partner integration. A delivery is an ordinary workflow — a plain `operations` list — stored in `{stage}-deliveries` and run by '
  name: Index One Deliveries API
  slug: indexone-io-deliveries-api
- baseURL: https://api.indexone.io
  baseurl_source: declared
  description: 'Direct access to the execution engine: run an operation graph, backtest or validate a workflow, and read the live operation catalog. `GET /schema` needs no credentials; the rest take the API key alone'
  name: Index One Execution Engine API
  slug: indexone-io-execution-engine-api
- baseURL: https://api.indexone.io
  baseurl_source: declared
  description: Execution history for workflows and deliveries. One execution row per operation group per fire.
  name: Index One Executions API
  slug: indexone-io-executions-api
- baseURL: https://api.indexone.io
  baseurl_source: declared
  description: Teams own indices, workflows, deliveries, datasets, API keys and the Stripe subscription. Every resource in the API is scoped to a team.
  name: Index One Teams API
  slug: indexone-io-teams-api
- baseURL: https://api.indexone.io
  baseurl_source: declared
  description: The authenticated user's own record, including team membership.
  name: Index One Users API
  slug: indexone-io-users-api
- baseURL: https://api.indexone.io
  baseurl_source: declared
  description: 'The current index plane: workflows (`idx_...`) are operation graphs executed by the coordinator. `POST /workflows` deploys one; `GET /query` and the index read operations of `POST /execute` read its d'
  name: Index One Workflows API
  slug: indexone-io-workflows-api
artifact_total: 30
common:
- group: agent
  href: https://artifacts.apis.io/indexone-io/agentic-access/indexone-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/indexone-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/indexone-io/rate-limits/indexone-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/indexone-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/indexone-io/plans/indexone-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/indexone-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/indexone-io/rules/indexone-io-rules.yml
  title: ''
  type: Spectral
  url: rules/indexone-io-rules.yml
- group: design
  href: https://artifacts.apis.io/indexone-io/json-ld/indexone-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/indexone-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/indexone-io/vocabulary/indexone-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/indexone-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/indexone-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/indexone-io/data-model/indexone-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/indexone-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/indexone-io/components/indexone-io-components.yml
  title: ''
  type: Components
  url: components/indexone-io-components.yml
- group: operate
  href: https://artifacts.apis.io/indexone-io/changelog/indexone-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/indexone-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/indexone-io/conventions/indexone-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/indexone-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/indexone-io/sandbox/indexone-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/indexone-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/indexone-io/scopes/indexone-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/indexone-io-scopes.yml
- group: operate
  href: https://artifacts.apis.io/indexone-io/lifecycle/indexone-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/indexone-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/indexone-io/lifecycle/indexone-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/indexone-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/indexone-io/errors/indexone-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/indexone-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/indexone-io/conformance/indexone-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/indexone-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/indexone-io/llms/indexone-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/indexone-io-llms.txt
- group: build
  href: https://artifacts.apis.io/indexone-io/mcp/indexone-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/indexone-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/indexone-io/mcp/indexone-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/indexone-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/indexone-io/well-known/indexone-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/indexone-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/indexone-io/hosts/indexone-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/indexone-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/indexone-io/vendors/indexone-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/indexone-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/indexone-io/packages/indexone-io-packages.yml
  title: ''
  type: SDKs
  url: packages/indexone-io-packages.yml
- group: build
  href: https://artifacts.apis.io/indexone-io/packages/indexone-io-packages.yml
  title: ''
  type: Packages
  url: packages/indexone-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/indexone-io/authentication/indexone-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/indexone-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://indexone.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.indexone.io/
- group: docs
  title: ''
  type: Documentation
  url: https://indexone.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://indexone.io/docs/reference/users
- group: start
  title: ''
  type: GettingStarted
  url: https://indexone.io/docs/start/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://indexone.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://indexone.io/register
- group: start
  title: ''
  type: Login
  url: https://indexone.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://indexone.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://indexone.io/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/index1one
- group: build
  title: Python SDK
  type: SDK
  url: https://github.com/index1one/indexone-sdk
- group: operate
  title: ''
  type: Support
  url: https://indexone.io/contact
- group: auth
  href: https://artifacts.apis.io/indexone-io/security/indexone-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/indexone-io-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://indexone.io/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://indexone.io/docs/start/environments
created: '2026-12-25'
description: 'Index One is index infrastructure: a platform for designing, backtesting and running rules-based and basket indices on point-in-time global end-of-day data, with live calculation, corporate-action handling and delivery of index values and holdings by API, SFTP, webhook or MCP. Index providers, asset managers, ETF issuers, developers and individual investors use the same engine through a REST API at api.indexone.io and a remote MCP server at mcp.indexone.io. Operated by Index One Limited.'
image: https://indexone.io/logo-512.png
json_schemas:
- name: ApiKey
  property_count: 4
  slug: indexone-io-api-key
- name: DeliveryOperationNode
  property_count: 5
  slug: indexone-io-delivery-operation-node
- name: IndexValue
  property_count: 2
  slug: indexone-io-index-value
- name: OperationResult
  property_count: 4
  slug: indexone-io-operation-result
- name: QueryResponse
  property_count: 4
  slug: indexone-io-query-response
- name: Workflow
  property_count: 18
  slug: indexone-io-workflow
jsonld:
- class_count: 8
  name: Indexone Io Context
  property_count: 36
  slug: indexone-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.indexone.io over streamable HTTP requiring OAuth; 22 tools listed.
  name: Index One MCP Server
  slug: indexone
modified: '2026-12-25'
name: Index One
nav: Providers
network: true
overview: 'Index One publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including API Keys API, Authentication API, Backtests API, and 9 more. Tagged areas include Indices, Index Calculation, Backtesting, Financial Data, and Investment Management.


  The Index One catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Index One''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, pricing, and 35 more developer resources.'
plans:
- name: Index One Plans Pricing
  plan_count: 4
  slug: indexone-io-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 6
  name: Index One Rate Limits
  slug: indexone-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Index One API Rules
  rule_count: 69
  severity_counts:
    error: 59
    hint: 0
    info: 3
    warn: 7
  slug: indexone-io-rules
scopes:
- name: Index One Scopes
  scope_count: 1
  slug: indexone-io-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 66.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.88
      facet: regulatory
      mean: 20.6
      score: 39.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.07
  coverage:
    artifact_dirs: 29
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 81.8
    developer_ergonomics: 69.2
    discoverability: 75.0
    operational_transparency: 54.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 39.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Index One Authentication
  slug: indexone-io-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Index One Domain Security
  slug: indexone-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: build-and-backtest-index
  slug: indexone-io-build-and-backtest-index
  url: https://artifacts.apis.io/indexone-io/skills/indexone-io-build-and-backtest-index.md
- name: deploy-live-index
  slug: indexone-io-deploy-live-index
  url: https://artifacts.apis.io/indexone-io/skills/indexone-io-deploy-live-index.md
- name: read-index-data
  slug: indexone-io-read-index-data
  url: https://artifacts.apis.io/indexone-io/skills/indexone-io-read-index-data.md
slug: indexone-io
tags:
- Indices
- Index Calculation
- Backtesting
- Financial Data
- Investment Management
- ETFs
- MCP
- Fintech
website: https://indexone.io/
---
