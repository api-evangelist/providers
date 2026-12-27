---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: GridSense Agentic Access
  operation_count: 6
  slug: azurecontainerapps-io-agentic-access
  summary_line: 6 operations
api_count: 2
apis:
- baseURL: https://ca-gridsense-api.graygrass-d97f5d2b.eastus2.azurecontainerapps.io
  baseurl_source: declared
  description: The Grid Advice API from GridSense, for grid advice.
  name: GridSense Grid Advice API
  slug: azurecontainerapps-io-grid-advice-api
- baseURL: https://ca-gridsense-api.graygrass-d97f5d2b.eastus2.azurecontainerapps.io
  baseurl_source: declared
  description: The GridSense API from GridSense, for gridsense.
  name: GridSense Grid Sense API
  slug: azurecontainerapps-io-gridsense-api
- baseURL: https://ca-gridsense-api.graygrass-d97f5d2b.eastus2.azurecontainerapps.io
  baseurl_source: declared
  description: The Health API from GridSense, for health.
  name: GridSense Health API
  slug: azurecontainerapps-io-health-api
- baseURL: https://ca-gridsense-api.graygrass-d97f5d2b.eastus2.azurecontainerapps.io
  baseurl_source: declared
  description: The Pairs API from GridSense, for pairs.
  name: GridSense Pairs API
  slug: azurecontainerapps-io-pairs-api
- baseURL: https://ca-gridsense-api.graygrass-d97f5d2b.eastus2.azurecontainerapps.io
  baseurl_source: declared
  description: The Status API from GridSense, for status.
  name: GridSense Status API
  slug: azurecontainerapps-io-status-api
- baseURL: https://ca-gridsense-api.graygrass-d97f5d2b.eastus2.azurecontainerapps.io
  baseurl_source: declared
  description: The Track Record API from GridSense, for track record.
  name: GridSense Track Record API
  slug: azurecontainerapps-io-track-record-api
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/azurecontainerapps-io/agentic-access/azurecontainerapps-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/azurecontainerapps-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/azurecontainerapps-io/plans/azurecontainerapps-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/azurecontainerapps-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/azurecontainerapps-io/rules/azurecontainerapps-io-rules.yml
  title: ''
  type: Spectral
  url: rules/azurecontainerapps-io-rules.yml
- group: design
  href: https://artifacts.apis.io/azurecontainerapps-io/json-ld/azurecontainerapps-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/azurecontainerapps-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/azurecontainerapps-io/vocabulary/azurecontainerapps-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/azurecontainerapps-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/azurecontainerapps-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/azurecontainerapps-io/data-model/azurecontainerapps-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/azurecontainerapps-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/azurecontainerapps-io/changelog/azurecontainerapps-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/azurecontainerapps-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/azurecontainerapps-io/conventions/azurecontainerapps-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/azurecontainerapps-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/azurecontainerapps-io/authentication/azurecontainerapps-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/azurecontainerapps-io-authentication.yml
- group: operate
  href: https://artifacts.apis.io/azurecontainerapps-io/lifecycle/azurecontainerapps-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/azurecontainerapps-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/azurecontainerapps-io/lifecycle/azurecontainerapps-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/azurecontainerapps-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/azurecontainerapps-io/errors/azurecontainerapps-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/azurecontainerapps-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/azurecontainerapps-io/conformance/azurecontainerapps-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/azurecontainerapps-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/azurecontainerapps-io/overlays/azurecontainerapps-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/azurecontainerapps-io-openapi-overlay.yaml
- group: build
  href: https://artifacts.apis.io/azurecontainerapps-io/mcp/azurecontainerapps-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/azurecontainerapps-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/azurecontainerapps-io/mcp/azurecontainerapps-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/azurecontainerapps-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/azurecontainerapps-io/hosts/azurecontainerapps-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/azurecontainerapps-io-hosts.yml
- group: auth
  href: https://artifacts.apis.io/azurecontainerapps-io/security/azurecontainerapps-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/azurecontainerapps-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ca-gridsense-api.graygrass-d97f5d2b.eastus2.azurecontainerapps.io/
created: '2026-12-24'
description: GridSense is a remote Model Context Protocol (MCP) service that publishes backtested crypto grid-bot settings for 17 trading pairs. For a given pair and risk level (low, medium, high) it returns a price range, grid count, and a stop-loss or sit-out signal together with a 30-day backtest return and drawdown versus a naive grid baseline. Free endpoints expose the list of supported pairs and a live track record; paid grid advice is metered per call in USDC on Solana via the x402 payment protocol. The service is a single-maintainer project published to the official Model Context Protocol registry under io.github.1wflores/gridsense and is deployed as a container on Microsoft Azure Container Apps.
jsonld:
- class_count: 2
  name: Azurecontainerapps Io Context
  property_count: 6
  slug: azurecontainerapps-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at ca-gridsense-api.graygrass-d97f5d2b.eastus2.azurecontainerapps.io over streamable HTTP; 3 tools listed.
  name: GridSense MCP Server
  slug: io-github-1wflores-gridsense
modified: '2026-12-24'
name: GridSense
nav: Providers
network: true
overview: 'GridSense publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Grid Advice API, Grid Sense API, Health API, and 3 more. Tagged areas include MCP, Cryptocurrency, Trading Bots, Grid Trading, and Backtesting.


  The GridSense catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  GridSense''s developer surface includes changelog, authentication, and 18 more developer resources.'
plans:
- name: GridSense Plans Pricing
  plan_count: 2
  slug: azurecontainerapps-io-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: GridSense Rate Limits
  slug: azurecontainerapps-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: GridSense API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: azurecontainerapps-io-rules
score:
  band: thin
  composite: 32.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.55
      facet: regulatory
      mean: 13.2
      score: 9.5
      weight: 0.15
    base: 33.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.6
  coverage:
    artifact_dirs: 29
    catalog_earned: 53.8
    catalog_earned_first_party: 8.0
    catalog_gap: 61.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 35.6
    contract_quality: 54.1
    developer_ergonomics: 13.4
    discoverability: 65.0
    operational_transparency: 21.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: GridSense Authentication
  slug: azurecontainerapps-io-authentication
  summary_line: x402 · 2 schemes
- kind: domain-security
  name: GridSense Domain Security
  slug: azurecontainerapps-io-domain-security
  summary_line: TLSv1.3
skill_count: 2
skills:
- name: azurecontainerapps-io-check-track-record
  slug: azurecontainerapps-io-check-track-record
  url: https://artifacts.apis.io/azurecontainerapps-io/skills/azurecontainerapps-io-check-track-record.md
- name: azurecontainerapps-io-get-grid-bot-advice
  slug: azurecontainerapps-io-get-grid-bot-advice
  url: https://artifacts.apis.io/azurecontainerapps-io/skills/azurecontainerapps-io-get-grid-bot-advice.md
slug: azurecontainerapps-io
tags:
- MCP
- Cryptocurrency
- Trading Bots
- Grid Trading
- Backtesting
- x402
- Solana
- USDC
- Agents
website: https://ca-gridsense-api.graygrass-d97f5d2b.eastus2.azurecontainerapps.io/
---
