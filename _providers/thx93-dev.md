---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: THX93 Agentic Access
  operation_count: 5
  slug: thx93-dev-agentic-access
  summary_line: 5 operations · 5 acting
api_count: 2
apis:
- description: Remote streamable-HTTP MCP server for Agent Evidence API. Exposes research_evidence (paid per call over x402), preview_evidence, sample and health; initialize and tools/list are free.
  name: Agent Evidence MCP Server
  slug: agent-evidence-mcp
- description: 'Remote streamable-HTTP MCP server serving US National Weather Service data for agents: get-alerts for a two-letter state code and get-forecast for a latitude and longitude, paid per call over x402, wi'
  name: Weather MCP Server
  slug: weather-mcp
- baseURL: https://agent-evidence.thx93.dev
  baseurl_source: declared
  description: The Evidence API from THX93, for evidence.
  name: THX93 Evidence API
  slug: thx93-dev-evidence-api
- baseURL: https://agent-evidence.thx93.dev
  baseurl_source: declared
  description: The Mcp API from THX93, for mcp.
  name: THX93 MCP API
  slug: thx93-dev-mcp-api
- baseURL: https://agent-evidence.thx93.dev
  baseurl_source: declared
  description: The Weather API from THX93, for weather.
  name: THX93 Weather API
  slug: thx93-dev-weather-api
artifact_total: 14
common:
- group: agent
  href: https://artifacts.apis.io/thx93-dev/agentic-access/thx93-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/thx93-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/thx93-dev/rate-limits/thx93-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/thx93-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/thx93-dev/plans/thx93-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/thx93-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/thx93-dev/rules/thx93-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/thx93-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/thx93-dev/vocabulary/thx93-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/thx93-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/thx93-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/thx93-dev/cli/thx93-dev-cli.yml
  title: ''
  type: CLI
  url: cli/thx93-dev-cli.yml
- group: operate
  href: https://artifacts.apis.io/thx93-dev/changelog/thx93-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/thx93-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/thx93-dev/conventions/thx93-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/thx93-dev-conventions.yml
- group: start
  href: https://artifacts.apis.io/thx93-dev/sandbox/thx93-dev-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/thx93-dev-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/thx93-dev/authentication/thx93-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/thx93-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/thx93-dev/lifecycle/thx93-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/thx93-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/thx93-dev/errors/thx93-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/thx93-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/thx93-dev/conformance/thx93-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/thx93-dev-conformance.yml
- group: other
  href: https://artifacts.apis.io/thx93-dev/overlays/thx93-dev-agent-evidence-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/thx93-dev-agent-evidence-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/thx93-dev/llms/thx93-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thx93-dev-llms.txt
- group: build
  href: https://artifacts.apis.io/thx93-dev/mcp/thx93-dev-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/thx93-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/thx93-dev/mcp/thx93-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/thx93-dev-mcp.yml
- group: other
  href: https://artifacts.apis.io/thx93-dev/hosts/thx93-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/thx93-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/thx93-dev/integrations/thx93-dev-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/thx93-dev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/thx93-dev/vendors/thx93-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/thx93-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/thx93-dev/packages/thx93-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/thx93-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/thx93-dev/packages/thx93-dev-packages.yml
  title: ''
  type: Packages
  url: packages/thx93-dev-packages.yml
- group: auth
  href: https://artifacts.apis.io/thx93-dev/security/thx93-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thx93-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thx93.dev/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Thx93
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/Thx93/agent-evidence-api
- group: docs
  title: ''
  type: Documentation
  url: https://agent-evidence.thx93.dev/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://agent-evidence.thx93.dev/llms.txt
- group: docs
  title: ''
  type: APIReference
  url: https://agent-evidence.thx93.dev/openapi.json
created: '2026-12-24'
description: 'THX93 (thx93.dev) is an independent builder shipping machine-first services for AI agents. Its main product, Agent Evidence API, verifies claims against public web sources: an agent sends a question and the URLs to check, and gets back cited excerpts with source URL, retrieval time and a content hash, plus a supported / contradicted / mixed / inconclusive assessment. The same origin serves US National Weather Service alerts and forecasts. Both are exposed as HTTP endpoints and as remote streamable-HTTP MCP servers, paid per call in USDC on Base over the x402 protocol with no API key, account or signup, and the service publishes an OpenAPI 3.1 contract, an llms.txt and an x402 capability manifest.'
image: https://agent-evidence.thx93.dev/icon.png
layout: provider
mcp_servers:
- description: Remote MCP server at agent-evidence.thx93.dev.
  name: Agent Evidence API MCP servers
  slug: agent-evidence-api-mcp-servers
modified: '2026-12-24'
name: THX93
nav: Providers
network: true
overview: 'THX93 publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Evidence API, MCP API, Weather API, and 2 more. Tagged areas include Company, AI Agents, Claim Verification, Fact Checking, and MCP.


  The THX93 catalog on APIs.io includes 1 Spectral governance ruleset.


  THX93''s developer surface includes CLI, changelog, sandbox, authentication, documentation, pricing, API reference, and 23 more developer resources.'
plans:
- name: THX93 Plans Pricing
  plan_count: 2
  slug: thx93-dev-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 3
  name: THX93 Rate Limits
  slug: thx93-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: THX93 API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: thx93-dev-rules
score:
  band: developing
  composite: 44.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 16.6
      score: 13.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.12
  coverage:
    artifact_dirs: 26
    catalog_earned: 62.8
    catalog_earned_first_party: 20.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 53.3
    developer_ergonomics: 52.9
    discoverability: 75.0
    operational_transparency: 47.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 13.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: THX93 Authentication
  slug: thx93-dev-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: THX93 Domain Security
  slug: thx93-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: us-weather-alerts-and-forecast
  slug: thx93-dev-us-weather
  url: https://artifacts.apis.io/thx93-dev/skills/thx93-dev-us-weather.md
- name: verify-claim-with-evidence
  slug: thx93-dev-verify-claim
  url: https://artifacts.apis.io/thx93-dev/skills/thx93-dev-verify-claim.md
slug: thx93-dev
tags:
- Company
- AI Agents
- Claim Verification
- Fact Checking
- MCP
- x402
- Micropayments
- Weather
- Web Evidence
website: https://thx93.dev/
---
