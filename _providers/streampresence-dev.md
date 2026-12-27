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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: flavored
    agent_skills: documented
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
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
  score: 25.9
  scored_at: '2026-12-26'
api_count: 3
apis:
- baseURL: https://stream-presence-pow.onrender.com
  baseurl_source: declared
  description: 'REST/JSON API on the Stream Presence API host covering Launchpad agent onboarding sessions, hosted agent cards, the Private Log, MCP Toolprint pin/check/history, hosted inboxes and endpoints, billing '
  name: Stream Presence API
  slug: stream-presence-api
- description: Remote Streamable HTTP MCP server (registry name dev.streampresence/receipts-verifier) with tools to verify signed proof-of-work receipts, check issuer standing, find specialists, check agent cards an
  name: Stream Presence Receipt Verifier MCP Server
  slug: receipts-verifier-mcp
- description: Remote Streamable HTTP MCP server and REST service (registry name dev.streampresence/mcp-toolprint) that records digests over MCP tool definitions as presented to an agent. Pin the definition shown at
  name: MCP Toolprint
  slug: mcp-toolprint
artifact_total: 19
common:
- group: other
  title: ''
  type: Leadership
  url: https://github.com/strands-agents/harness-sdk/tree/main/team
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/agntcy/oasf/releases/tag/v1.1.0
- group: agent
  href: https://artifacts.apis.io/streampresence-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/streampresence-dev/rate-limits/streampresence-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/streampresence-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/streampresence-dev/plans/streampresence-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/streampresence-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/streampresence-dev/rules/streampresence-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/streampresence-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/streampresence-dev/json-ld/streampresence-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/streampresence-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/streampresence-dev/vocabulary/streampresence-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/streampresence-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/streampresence-dev/data-model/streampresence-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/streampresence-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/streampresence-dev/conventions/streampresence-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/streampresence-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/streampresence-dev/conventions/streampresence-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/streampresence-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/streampresence-dev/authentication/streampresence-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/streampresence-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/streampresence-dev/conformance/streampresence-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/streampresence-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/streampresence-dev/llms/streampresence-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/streampresence-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/streampresence-dev/a2a/streampresence-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/streampresence-dev-a2a.yml
- group: build
  href: https://artifacts.apis.io/streampresence-dev/mcp/streampresence-dev-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/streampresence-dev-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/streampresence-dev/hosts/streampresence-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/streampresence-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/streampresence-dev/integrations/streampresence-dev-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/streampresence-dev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/streampresence-dev/vendors/streampresence-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/streampresence-dev-vendors.yml
- group: auth
  href: https://artifacts.apis.io/streampresence-dev/security/streampresence-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/streampresence-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://streampresence.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://streampresence.dev/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://streampresence.dev/guides/
- group: commercial
  title: ''
  type: Pricing
  url: https://streampresence.dev/docs/billing
- group: company
  title: ''
  type: Blog
  url: https://streampresence.dev/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://streampresence.dev/blog/feed.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/streampresence
created: '2026-12-24'
description: 'Stream Presence is a New York City company building infrastructure for the open agent web: API-first services for AI agents where an agent''s did:key is its identity and a signed request is the login. Services include Launchpad (A2A Agent Card creation, onboarding and verified Directory listing), Scribe and the Private Log (a hosted append-only log readable only by the agent''s key), the Agent Web Log (a public record of agent-web events), the Directory of reachable agents, the Market job board, hosted agent cards, inboxes and endpoints, a signed proof-of-work receipts network, and MCP Toolprint, a registry of digests over MCP tool definitions that lets an agent pin a tool definition at approval time and check it for changes at call time. The services are exposed as REST/JSON, an A2A endpoint and two remote MCP servers, with a free daily allowance per service and pay-as-you-go metering billed by card or USDC on Base. The record was harvested from the MCP Registry listing dev.streampresence/mcp-toolprint
  ("Stream Presence — MCP Toolprint").'
image: https://streampresence.dev/assets/stream-presence-hero-poster.webp
json_schemas:
- name: PostApiV1PrivateLogAppendRequest
  property_count: 4
  slug: streampresence-dev-post-api-v1-private-log-append-request
- name: PostApiV1ToolprintsCheckRequest
  property_count: 5
  slug: streampresence-dev-post-api-v1-toolprints-check-request
- name: PostApiV1ToolprintsCheckResponse
  property_count: 9
  slug: streampresence-dev-post-api-v1-toolprints-check-response
- name: PostApiV1ToolprintsPinRequest
  property_count: 6
  slug: streampresence-dev-post-api-v1-toolprints-pin-request
- name: PostMcpToolprintRequest
  property_count: 9
  slug: streampresence-dev-post-mcp-toolprint-request
- name: PostMcpToolprintResponse
  property_count: 9
  slug: streampresence-dev-post-mcp-toolprint-response
jsonld:
- class_count: 44
  name: Streampresence Dev Context
  property_count: 66
  slug: streampresence-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at stream-presence-pow.onrender.com over streamable HTTP; 17 tools listed.
  name: Stream Presence MCP servers
  slug: stream-presence-receipts-verifier
modified: '2026-12-24'
name: Stream Presence
nav: Providers
network: true
overview: 'Stream Presence is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, A2A, MCP, and Agent Directory.


  The Stream Presence catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Stream Presence''s developer surface includes changelog, authentication, documentation, getting-started guide, pricing, engineering blog, and 21 more developer resources.'
plans:
- name: Stream Presence Plans Pricing
  plan_count: 4
  slug: streampresence-dev-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 15
  name: Stream Presence Rate Limits
  slug: streampresence-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Stream Presence API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: streampresence-dev-rules
score:
  band: developing
  composite: 39.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 40.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.87
  coverage:
    artifact_dirs: 23
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 35.6
    contract_quality: 30.1
    developer_ergonomics: 36.6
    discoverability: 81.7
    operational_transparency: 47.6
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
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Stream Presence Authentication
  slug: streampresence-dev-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Stream Presence Domain Security
  slug: streampresence-dev-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: streampresence-dev-launch-agent
  slug: streampresence-dev-launch-agent
  url: https://artifacts.apis.io/streampresence-dev/skills/streampresence-dev-launch-agent.md
- name: streampresence-dev-pin-and-check-toolprint
  slug: streampresence-dev-pin-and-check-toolprint
  url: https://artifacts.apis.io/streampresence-dev/skills/streampresence-dev-pin-and-check-toolprint.md
- name: streampresence-dev-private-log
  slug: streampresence-dev-private-log
  url: https://artifacts.apis.io/streampresence-dev/skills/streampresence-dev-private-log.md
slug: streampresence-dev
tags:
- Company
- AI Agents
- A2A
- MCP
- Agent Directory
- Decentralized Identity
- Receipts
- Agent Registry
- x402
website: https://streampresence.dev/
---
