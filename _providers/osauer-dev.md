---
access_model:
  confidence: medium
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
  - sandbox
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
    cli: full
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
    operation_distinctiveness: false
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
  score: 22.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Local stdio Model Context Protocol server (`canary mcp`) from Canary for Interactive Brokers, exposing read-only canary_* tools (daily brief, portfolio, positions, market regime, broker reporting, len
  name: Canary IBKR MCP Server
  slug: canary-mcp-server
- description: Canary for IBKR API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-24); not the provider's own document.
  name: Canary for IBKR API
  slug: osauer-dev-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/osauer-dev/rules/osauer-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/osauer-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/osauer-dev/json-ld/osauer-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/osauer-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/osauer-dev/vocabulary/osauer-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/osauer-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/osauer-dev/data-model/osauer-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/osauer-dev-data-model.yml
- group: build
  href: https://artifacts.apis.io/osauer-dev/cli/osauer-dev-cli.yml
  title: ''
  type: CLI
  url: cli/osauer-dev-cli.yml
- group: design
  href: https://artifacts.apis.io/osauer-dev/conventions/osauer-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/osauer-dev-conventions.yml
- group: start
  href: https://artifacts.apis.io/osauer-dev/sandbox/osauer-dev-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/osauer-dev-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/osauer-dev/lifecycle/osauer-dev-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/osauer-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/osauer-dev/lifecycle/osauer-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/osauer-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/osauer-dev/conformance/osauer-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/osauer-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/osauer-dev/llms/osauer-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/osauer-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/osauer-dev/mcp/osauer-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/osauer-dev-mcp.yml
- group: other
  href: https://artifacts.apis.io/osauer-dev/hosts/osauer-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/osauer-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/osauer-dev/integrations/osauer-dev-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/osauer-dev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/osauer-dev/vendors/osauer-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/osauer-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/osauer-dev/packages/osauer-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/osauer-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/osauer-dev/packages/osauer-dev-packages.yml
  title: ''
  type: Packages
  url: packages/osauer-dev-packages.yml
- group: auth
  href: https://artifacts.apis.io/osauer-dev/security/osauer-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/osauer-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://osauer.dev/canary/
- group: docs
  title: ''
  type: Documentation
  url: https://osauer.dev/canary/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://osauer.dev/canary/docs/start/install.html
- group: docs
  title: MCP tools reference
  type: APIReference
  url: https://osauer.dev/canary/docs/reference/mcp-tools.html
- group: docs
  title: CLI reference
  type: APIReference
  url: https://osauer.dev/canary/docs/reference/cli.html
- group: operate
  title: ''
  type: Support
  url: https://osauer.dev/canary/feedback/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/osauer
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/osauer/canary
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/osauer/canary/blob/main/CHANGELOG.md
- group: operate
  title: ''
  type: Releases
  url: https://osauer.dev/canary/docs/reference/releases.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://github.com/osauer/canary/blob/main/PRIVACY.md
- group: auth
  title: ''
  type: Security
  url: https://github.com/osauer/canary/blob/main/SECURITY.md
- group: commercial
  title: Impressum
  type: Legal
  url: https://osauer.dev/impressum/
coverage:
  checked: '2026-12-24'
  detail: Canary is a local stdio MCP server and CLI with no hosted API; its handbook documents 50+ canary_* MCP tools and CLI commands as HTML, but neither the docs, llms.txt nor the osauer/canary repository (whose only .proto files are vendored Futu OpenD protocol definitions, package com.futu.openapi.pb) publish an OpenAPI, AsyncAPI, GraphQL or tool-schema contract.
  evidence:
  - status: 200
    url: https://osauer.dev/canary/docs/reference/mcp-tools.html
  - status: 200
    url: https://osauer.dev/llms.txt
  - status: 200
    url: https://raw.githubusercontent.com/osauer/canary/main/docs/mcp-server.json
  - status: 200
    url: https://raw.githubusercontent.com/osauer/canary/main/pkg/futu/internal/pb/proto/Common.proto
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-24'
description: Canary is an open-source (MIT) Interactive Brokers (IBKR) MCP server, risk-desk CLI and Go TWS API client built by Oliver Sauer and published at osauer.dev. It runs locally against your own IBKR account, reads portfolio, market regime and Flex reporting data, checks positions against your risk rules every minute, and drafts protective orders that only you can send from TWS. Claude and other MCP hosts, scripts using the JSON CLI, and a paired phone app all read the same figures; Go developers can build on its IBKR client package.
image: https://osauer.dev/canary/social/canary-icon.png
json_schemas:
- name: PatchApiSettingsRequest
  property_count: 2
  slug: osauer-dev-patch-api-settings-request
- name: PatchApiSettingsResponse
  property_count: 1
  slug: osauer-dev-patch-api-settings-response
jsonld:
- class_count: 2
  name: Osauer Dev Context
  property_count: 2
  slug: osauer-dev-context
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 52 tools listed.
  name: Canary IBKR MCP Server
  slug: canary-mcp
modified: '2026-12-24'
name: Canary for IBKR
nav: Providers
network: true
overview: 'Canary for IBKR is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, Interactive Brokers, Trading, and Risk Management.


  The Canary for IBKR catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Canary for IBKR''s developer surface includes CLI, sandbox, documentation, getting-started guide, API reference, support, changelog, and 24 more developer resources.'
plans:
- name: Canary for IBKR Plans Pricing
  plan_count: 0
  slug: osauer-dev-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: Canary for IBKR Rate Limits
  slug: osauer-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: Canary for IBKR API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: osauer-dev-rules
score:
  band: thin
  composite: 33.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.17
      facet: regulatory
      mean: 20.6
      score: 19.5
      weight: 0.15
    base: 33.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.21
  coverage:
    artifact_dirs: 25
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 35.6
    contract_quality: 21.1
    developer_ergonomics: 55.8
    discoverability: 63.3
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Canary for IBKR Authentication
  slug: osauer-dev-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Canary for IBKR Domain Security
  slug: osauer-dev-domain-security
  summary_line: TLSv1.3
slug: osauer-dev
tags:
- Company
- MCP
- Interactive Brokers
- Trading
- Risk Management
- Go
- CLI
- Open Source
- Brokerage
website: https://osauer.dev/canary/
---
