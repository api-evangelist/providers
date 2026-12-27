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
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.4
  scored_at: '2026-12-26'
api_count: 3
apis:
- baseURL: https://api.rudow.ai
  baseurl_source: declared
  description: 'HTTP ingest API for sending application log entries to a Rudow project from any language. Requests are authenticated with a project ingest key (prefixed alog_) sent as a Bearer token and carry a JSON '
  name: Rudow Ingest API
  slug: rudow-ingest-api
- description: Hosted Model Context Protocol server (Streamable HTTP) that lets MCP clients query Rudow projects, logs, metrics and incidents, and with a Read and write connection create projects and ingest keys, ch
  name: Rudow MCP Server
  slug: rudow-mcp-server
- description: Free, open-source local (stdio) MCP server that lets an AI coding agent read, search and summarize log files on the developer's own machine, with no account, no API key and no data leaving the machine
  name: Rudow Local MCP
  slug: rudow-local-mcp
artifact_total: 13
common:
- group: operate
  href: https://artifacts.apis.io/rudow-ai/rate-limits/rudow-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rudow-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rudow-ai/plans/rudow-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rudow-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rudow-ai/rules/rudow-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/rudow-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/rudow-ai/json-ld/rudow-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rudow-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/rudow-ai/vocabulary/rudow-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rudow-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/rudow-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/rudow-ai/data-model/rudow-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rudow-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/rudow-ai/cli/rudow-ai-cli.yml
  title: ''
  type: CLI
  url: cli/rudow-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/rudow-ai/conventions/rudow-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rudow-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/rudow-ai/authentication/rudow-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rudow-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/rudow-ai/scopes/rudow-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/rudow-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/rudow-ai/lifecycle/rudow-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rudow-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/rudow-ai/errors/rudow-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rudow-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rudow-ai/conformance/rudow-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rudow-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rudow-ai/llms/rudow-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rudow-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/rudow-ai/mcp/rudow-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/rudow-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/rudow-ai/mcp/rudow-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rudow-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/rudow-ai/well-known/rudow-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rudow-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/rudow-ai/hosts/rudow-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rudow-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/rudow-ai/integrations/rudow-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/rudow-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/rudow-ai/vendors/rudow-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rudow-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/rudow-ai/packages/rudow-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/rudow-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/rudow-ai/packages/rudow-ai-packages.yml
  title: ''
  type: Packages
  url: packages/rudow-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/rudow-ai/security/rudow-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rudow-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rudow.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://rudow.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://rudow.ai/docs
- group: company
  title: ''
  type: Blog
  url: https://rudow.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://rudow.ai/pricing
- group: operate
  title: ''
  type: Support
  url: https://rudow.ai/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rudow.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rudow.ai/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Markera-OU
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/prenzio
- group: other
  title: ''
  type: Subprocessors
  url: https://rudow.ai/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://rudow.ai/privacy
created: '2026-12-24'
description: Rudow is a read-only AI observability and log-visibility platform operated by Markera OÜ (Estonia). Applications send logs through the Node.js SDK (@rudow/node-logger), the Python SDK (rudow) or a plain HTTP ingest API, and Rudow provides full-text and natural-language log search, a metrics dashboard, automatic incident detection, AI chat over logs and post-mortem drafting. AI coding agents such as Claude Code, Cursor, Windsurf and Codex CLI query production logs, metrics and incidents through Rudow's hosted MCP server (OAuth browser sign-in or alogmcp_ MCP keys), an open-source stdio wrapper, or the free Rudow Local MCP server that reads log files on the developer's own machine.
image: https://kinlane-productions2.s3.amazonaws.com/apis-json/apis-json-logo.jpg
json_schemas:
- name: PostV1IngestRequest
  property_count: 1
  slug: rudow-ai-post-v1-ingest-request
jsonld:
- class_count: 1
  name: Rudow Ai Context
  property_count: 1
  slug: rudow-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.rudow.ai over streamable HTTP requiring OAuth; 23 tools listed.
  name: Rudow MCP Server
  slug: rudow-mcp-server
modified: '2026-12-24'
name: Rudow
nav: Providers
network: true
overview: 'Rudow is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including Ingest API, and 2 more. Tagged areas include Observability, Logging, Log Management, Incident Management, and MCP.


  The Rudow catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Rudow''s developer surface includes CLI, authentication, documentation, getting-started guide, engineering blog, pricing, support, and 29 more developer resources.'
plans:
- name: Rudow Plans Pricing
  plan_count: 4
  slug: rudow-ai-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 12
  name: Rudow Rate Limits
  slug: rudow-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Rudow API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: rudow-ai-rules
scopes:
- name: Rudow Scopes
  scope_count: 1
  slug: rudow-ai-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 47.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.04
      facet: regulatory
      mean: 15.1
      score: 35.4
      weight: 0.15
    base: 44.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.16
  coverage:
    artifact_dirs: 26
    catalog_earned: 80.2
    catalog_earned_first_party: 24.0
    catalog_gap: 34.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 23.1
    developer_ergonomics: 57.6
    discoverability: 80.0
    operational_transparency: 33.3
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Rudow Authentication
  slug: rudow-ai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Rudow Domain Security
  slug: rudow-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: rudow-send-logs
  slug: rudow-ai-send-logs
  url: https://artifacts.apis.io/rudow-ai/skills/rudow-ai-send-logs.md
slug: rudow-ai
tags:
- Observability
- Logging
- Log Management
- Incident Management
- MCP
- AI Agents
- Monitoring
- Developer Tools
website: https://rudow.ai/
---
