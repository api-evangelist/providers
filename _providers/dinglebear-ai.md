---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 71
  human_in_the_loop: 11
  name: dingleBEAR Agentic Access
  operation_count: 119
  slug: dinglebear-ai-agentic-access
  summary_line: 119 operations · 71 acting · 11 human-in-the-loop
api_count: 1
apis:
- description: 'Self-hosted Rust MCP server and CLI (registry name ai.dinglebear/rapprise, npm @dinglebear/rapprise) exposing a single apprise tool over authenticated stdio and Streamable HTTP transports (POST /mcp, '
  name: Apprise RMCP
  slug: apprise-rmcp
- description: Administrative mutation endpoints
  name: dingleBEAR Admin API
  slug: dinglebear-ai-admin-api
- description: The artifacts API from dingleBEAR, for artifacts.
  name: dingleBEAR Artifacts API
  slug: dinglebear-ai-artifacts-api
- description: The codex-control API from dingleBEAR, for codex-control.
  name: dingleBEAR Codex Control API
  slug: dinglebear-ai-codex-control-api
- description: Read-only source, domain, stats, status, and health endpoints
  name: dingleBEAR Discovery API
  slug: dinglebear-ai-discovery-api
- description: Summarize, map, search, and research endpoints
  name: dingleBEAR Exploration API
  slug: dinglebear-ai-exploration-api
- description: Read-only SourceGraph query/resolve/detail endpoints
  name: dingleBEAR Graph API
  slug: dinglebear-ai-graph-api
- description: Async extract job endpoints
  name: dingleBEAR Jobs API
  slug: dinglebear-ai-jobs-api
- description: Persistent agent memory endpoints
  name: dingleBEAR Memory API
  slug: dinglebear-ai-memory-api
- description: Mobile app session synchronization endpoints
  name: dingleBEAR Mobile API
  slug: dinglebear-ai-mobile-api
- description: The projections API from dingleBEAR, for projections.
  name: dingleBEAR Projections API
  slug: dinglebear-ai-projections-api
- description: The providers API from dingleBEAR, for providers.
  name: dingleBEAR Providers API
  slug: dinglebear-ai-providers-api
- description: Query, retrieve, ask, evaluate, and suggest endpoints
  name: dingleBEAR Rag API
  slug: dinglebear-ai-rag-api
- description: Unified source indexing entrypoint
  name: dingleBEAR Sources API
  slug: dinglebear-ai-sources-api
- description: The system API from dingleBEAR, for system.
  name: dingleBEAR System API
  slug: dinglebear-ai-system-api
- description: The uploads API from dingleBEAR, for uploads.
  name: dingleBEAR Uploads API
  slug: dinglebear-ai-uploads-api
- description: Scheduled watch definitions and runs
  name: dingleBEAR Watch API
  slug: dinglebear-ai-watch-api
artifact_total: 36
common:
- group: agent
  href: https://artifacts.apis.io/dinglebear-ai/agentic-access/dinglebear-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dinglebear-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/dinglebear-ai/rate-limits/dinglebear-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dinglebear-ai-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/dinglebear-ai/rules/dinglebear-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/dinglebear-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/dinglebear-ai/json-ld/dinglebear-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dinglebear-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/dinglebear-ai/vocabulary/dinglebear-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dinglebear-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/dinglebear-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/dinglebear-ai/data-model/dinglebear-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dinglebear-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/dinglebear-ai/cli/dinglebear-ai-cli.yml
  title: ''
  type: CLI
  url: cli/dinglebear-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/dinglebear-ai/changelog/dinglebear-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dinglebear-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/dinglebear-ai/conventions/dinglebear-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/dinglebear-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/dinglebear-ai/conventions/dinglebear-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dinglebear-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/dinglebear-ai/lifecycle/dinglebear-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dinglebear-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dinglebear-ai/errors/dinglebear-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dinglebear-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dinglebear-ai/conformance/dinglebear-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dinglebear-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/dinglebear-ai/overlays/dinglebear-ai-axon-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dinglebear-ai-axon-overlay.yaml
- group: build
  href: https://artifacts.apis.io/dinglebear-ai/mcp/dinglebear-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/dinglebear-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/dinglebear-ai/mcp/dinglebear-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dinglebear-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/dinglebear-ai/hosts/dinglebear-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/dinglebear-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/dinglebear-ai/integrations/dinglebear-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/dinglebear-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/dinglebear-ai/vendors/dinglebear-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/dinglebear-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/dinglebear-ai/packages/dinglebear-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/dinglebear-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/dinglebear-ai/packages/dinglebear-ai-packages.yml
  title: ''
  type: Packages
  url: packages/dinglebear-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/dinglebear-ai/scopes/dinglebear-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/dinglebear-ai-scopes.yml
- group: auth
  href: https://artifacts.apis.io/dinglebear-ai/authentication/dinglebear-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dinglebear-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/dinglebear-ai/security/dinglebear-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dinglebear-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dinglebear.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dinglebear-ai
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/dinglebear-ai/rapprise/blob/main/docs/README.md
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/dinglebear-ai/rapprise/blob/main/docs/QUICKSTART.md
- group: operate
  title: ''
  type: Support
  url: https://github.com/dinglebear-ai/rapprise/issues
created: '2026-12-24'
description: dingleBEAR (dinglebear.ai, GitHub organization dinglebear-ai) publishes open-source Rust Model Context Protocol (RMCP) servers and CLIs for self-hosted and homelab infrastructure. Its Apprise RMCP server (registry name ai.dinglebear/rapprise, npm package @dinglebear/rapprise, binary rapprise) exposes a single MCP tool, apprise, over authenticated stdio and Streamable HTTP transports. Agents use it to send tagged notifications through a preconfigured Apprise API server, run one-off sends to Apprise URL schemas, and check upstream health. HTTP mode supports loopback development, static bearer tokens, and Google OAuth, and the project is licensed AGPL-3.0. The organization also publishes sibling servers, including Cortex (homelab log intelligence over MCP, CLI and REST) and repositories for Gotify, Tailscale, UniFi and Unraid.
image: https://avatars.githubusercontent.com/u/301925356?v=4
json_schemas:
- name: Page_UploadStatus
  property_count: 4
  slug: dinglebear-ai-page-upload-status
- name: ResetResult
  property_count: 20
  slug: dinglebear-ai-reset-result
- name: RestAskRequest
  property_count: 23
  slug: dinglebear-ai-rest-ask-request
- name: RestMemoryRequest
  property_count: 23
  slug: dinglebear-ai-rest-memory-request
- name: RoutePlan
  property_count: 14
  slug: dinglebear-ai-route-plan
- name: SuccessEnvelope_RetrieveResult
  property_count: 9
  slug: dinglebear-ai-success-envelope-retrieve-result
jsonld:
- class_count: 120
  name: Dinglebear Ai Context
  property_count: 281
  slug: dinglebear-ai-context
layout: provider
mcp_servers:
- description: 'dingleBEAR publishes self-hosted Rust MCP servers. Apprise RMCP (ai.dinglebear/rapprise) is the primary profiled server; Axon and Cortex are siblings. None is hosted by dingleBEAR: each runs as a loca'
  name: dingleBEAR MCP servers
  slug: dinglebear-mcp-servers
modified: '2026-12-24'
name: dingleBEAR
nav: Providers
network: true
overview: 'dingleBEAR publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Admin API, Artifacts API, Codex Control API, and 14 more. Tagged areas include Company, MCP, Notification, Apprise, and Rust.


  The dingleBEAR catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  dingleBEAR''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, support, and 24 more developer resources.'
plans:
- name: dingleBEAR Plans Pricing
  plan_count: 0
  slug: dinglebear-ai-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 2
  name: dingleBEAR Rate Limits
  slug: dinglebear-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: dingleBEAR API Rules
  rule_count: 57
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 12
  slug: dinglebear-ai-rules
scopes:
- name: dingleBEAR Scopes
  scope_count: 5
  slug: dinglebear-ai-scopes
  summary_line: 5 scopes · authorizationCode
score:
  band: developing
  composite: 43.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.07
      facet: regulatory
      mean: 15.1
      score: 22.2
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 40.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.18
  coverage:
    artifact_dirs: 29
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 65.2
    developer_ergonomics: 55.2
    discoverability: 56.7
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: dingleBEAR Authentication
  slug: dinglebear-ai-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: dingleBEAR Domain Security
  slug: dinglebear-ai-domain-security
  summary_line: DNSSEC · DMARC
skill_count: 4
skills:
- name: agent-memory
  slug: dinglebear-ai-agent-memory
  url: https://artifacts.apis.io/dinglebear-ai/skills/dinglebear-ai-agent-memory.md
- name: index-and-ask
  slug: dinglebear-ai-index-and-ask
  url: https://artifacts.apis.io/dinglebear-ai/skills/dinglebear-ai-index-and-ask.md
- name: scheduled-watch
  slug: dinglebear-ai-scheduled-watch
  url: https://artifacts.apis.io/dinglebear-ai/skills/dinglebear-ai-scheduled-watch.md
- name: upload-and-index
  slug: dinglebear-ai-upload-and-index
  url: https://artifacts.apis.io/dinglebear-ai/skills/dinglebear-ai-upload-and-index.md
slug: dinglebear-ai
tags:
- Company
- MCP
- Notification
- Apprise
- Rust
- CLI
- Homelab
- Open Source
website: https://dinglebear.ai/
---
