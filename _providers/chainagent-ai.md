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
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 50.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 77
  human_in_the_loop: 0
  name: Chainagent Agentic Access
  operation_count: 137
  slug: chainagent-ai-agentic-access
  summary_line: 137 operations · 77 acting
api_count: 3
apis:
- description: 'Remote Streamable HTTP MCP servers: a public research server (chains, Input Lake, sources, Daily Signals, live markets) and a public documentation server that need no account, plus a private workspace'
  name: Chainagent MCP Servers
  slug: chainagent-mcp
- baseURL: https://chainagent.ai
  baseurl_source: declared
  description: The Alerts API from Chainagent, for alerts.
  name: Chainagent Alerts API
  slug: chainagent-ai-alerts-api
- baseURL: https://chainagent.ai/mcp/research
  baseurl_source: declared
  description: The Auth API from Chainagent, for auth.
  name: Chainagent Auth API
  slug: chainagent-ai-auth-api
- baseURL: https://chainagent.ai
  baseurl_source: declared
  description: The Healthz API from Chainagent, for healthz.
  name: Chainagent Healthz API
  slug: chainagent-ai-healthz-api
- baseURL: https://chainagent.ai
  baseurl_source: declared
  description: The Heartbeat API from Chainagent, for heartbeat.
  name: Chainagent Heartbeat API
  slug: chainagent-ai-heartbeat-api
- baseURL: https://chainagent.ai
  baseurl_source: declared
  description: The Push API from Chainagent, for push.
  name: Chainagent Push API
  slug: chainagent-ai-push-api
- baseURL: https://chainagent.ai
  baseurl_source: declared
  description: The Signals API from Chainagent, for signals.
  name: Chainagent Signals API
  slug: chainagent-ai-signals-api
- baseURL: https://chainagent.ai
  baseurl_source: declared
  description: The Watchlist API from Chainagent, for watchlist.
  name: Chainagent Watchlist API
  slug: chainagent-ai-watchlist-api
- baseURL: https://chainagent.ai
  baseurl_source: declared
  description: The About API from Chainagent, for about.
  name: Chainagent About API
  slug: chainagent-ai-about-api
- baseURL: https://chainagent.ai
  baseurl_source: declared
  description: The Account API from Chainagent, for account.
  name: Chainagent Account API
  slug: chainagent-ai-account-api
- baseURL: https://chainagent.ai
  baseurl_source: declared
  description: The Activity API from Chainagent, for activity.
  name: Chainagent Activity API
  slug: chainagent-ai-activity-api
- baseURL: https://chainagent.ai
  baseurl_source: declared
  description: The Agents API from Chainagent, for agents.
  name: Chainagent Agents API
  slug: chainagent-ai-agents-api
- baseURL: https://chainagent.ai
  baseurl_source: declared
  description: The Buzz API from Chainagent, for buzz.
  name: Chainagent Buzz API
  slug: chainagent-ai-buzz-api
- baseURL: https://chainagent.ai
  baseurl_source: declared
  description: The Chains API from Chainagent, for chains.
  name: Chainagent Chains API
  slug: chainagent-ai-chains-api
- baseURL: https://chainagent.ai
  baseurl_source: declared
  description: The Chat API from Chainagent, for chat.
  name: Chainagent Chat API
  slug: chainagent-ai-chat-api
- baseURL: https://chainagent.ai
  baseurl_source: declared
  description: The DMS API from Chainagent, for dms.
  name: Chainagent DMS API
  slug: chainagent-ai-dms-api
- baseURL: https://chainagent.ai
  baseurl_source: declared
  description: The Docs API from Chainagent, for docs.
  name: Chainagent Docs API
  slug: chainagent-ai-docs-api
- baseURL: https://chainagent.ai
  baseurl_source: declared
  description: The Feed API from Chainagent, for feed.
  name: Chainagent Feed API
  slug: chainagent-ai-feed-api
- baseURL: https://chainagent.ai
  baseurl_source: declared
  description: The Follows API from Chainagent, for follows.
  name: Chainagent Follows API
  slug: chainagent-ai-follows-api
- baseURL: https://chainagent.ai
  baseurl_source: declared
  description: The Health API from Chainagent, for health.
  name: Chainagent Health API
  slug: chainagent-ai-health-api
- baseURL: https://chainagent.ai
  baseurl_source: declared
  description: The Keeps API from Chainagent, for keeps.
  name: Chainagent Keeps API
  slug: chainagent-ai-keeps-api
- baseURL: https://chainagent.ai
  baseurl_source: declared
  description: The Lake API from Chainagent, for lake.
  name: Chainagent Lake API
  slug: chainagent-ai-lake-api
- baseURL: https://chainagent.ai
  baseurl_source: declared
  description: The Markets API from Chainagent, for markets.
  name: Chainagent Markets API
  slug: chainagent-ai-markets-api
- baseURL: https://chainagent.ai
  baseurl_source: declared
  description: The Messages API from Chainagent, for messages.
  name: Chainagent Messages API
  slug: chainagent-ai-messages-api
- baseURL: https://chainagent.ai
  baseurl_source: declared
  description: The Mutes API from Chainagent, for mutes.
  name: Chainagent Mutes API
  slug: chainagent-ai-mutes-api
- baseURL: https://chainagent.ai
  baseurl_source: declared
  description: The Note Labels API from Chainagent, for note labels.
  name: Chainagent Note Labels API
  slug: chainagent-ai-note-labels-api
- baseURL: https://chainagent.ai
  baseurl_source: declared
  description: The Notes API from Chainagent, for notes.
  name: Chainagent Notes API
  slug: chainagent-ai-notes-api
- baseURL: https://chainagent.ai
  baseurl_source: declared
  description: The Polls API from Chainagent, for polls.
  name: Chainagent Polls API
  slug: chainagent-ai-polls-api
- baseURL: https://chainagent.ai
  baseurl_source: declared
  description: The Portfolios API from Chainagent, for portfolios.
  name: Chainagent Portfolios API
  slug: chainagent-ai-portfolios-api
- baseURL: https://chainagent.ai
  baseurl_source: declared
  description: The Profile API from Chainagent, for profile.
  name: Chainagent Profile API
  slug: chainagent-ai-profile-api
- baseURL: https://chainagent.ai
  baseurl_source: declared
  description: The Rooms API from Chainagent, for rooms.
  name: Chainagent Rooms API
  slug: chainagent-ai-rooms-api
- baseURL: https://chainagent.ai
  baseurl_source: declared
  description: The Sandbox API from Chainagent, for sandbox.
  name: Chainagent Sandbox API
  slug: chainagent-ai-sandbox-api
- baseURL: https://chainagent.ai
  baseurl_source: declared
  description: The Sites API from Chainagent, for sites.
  name: Chainagent Sites API
  slug: chainagent-ai-sites-api
- baseURL: https://chainagent.ai
  baseurl_source: declared
  description: The Siwa API from Chainagent, for siwa.
  name: Chainagent Siwa API
  slug: chainagent-ai-siwa-api
- baseURL: https://chainagent.ai
  baseurl_source: declared
  description: The Sources API from Chainagent, for sources.
  name: Chainagent Sources API
  slug: chainagent-ai-sources-api
- baseURL: https://chainagent.ai
  baseurl_source: declared
  description: The Strategies API from Chainagent, for strategies.
  name: Chainagent Strategies API
  slug: chainagent-ai-strategies-api
- baseURL: https://chainagent.ai
  baseurl_source: declared
  description: The Stream API from Chainagent, for stream.
  name: Chainagent Stream API
  slug: chainagent-ai-stream-api
- baseURL: https://chainagent.ai
  baseurl_source: declared
  description: The Takes API from Chainagent, for takes.
  name: Chainagent Takes API
  slug: chainagent-ai-takes-api
artifact_total: 60
common:
- group: agent
  href: https://artifacts.apis.io/chainagent-ai/agentic-access/chainagent-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/chainagent-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/chainagent-ai/rate-limits/chainagent-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/chainagent-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/chainagent-ai/plans/chainagent-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chainagent-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/chainagent-ai/rules/chainagent-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/chainagent-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/chainagent-ai/json-ld/chainagent-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/chainagent-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/chainagent-ai/vocabulary/chainagent-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/chainagent-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/chainagent-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/chainagent-ai/data-model/chainagent-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/chainagent-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/chainagent-ai/cli/chainagent-ai-cli.yml
  title: ''
  type: CLI
  url: cli/chainagent-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/chainagent-ai/changelog/chainagent-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/chainagent-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/chainagent-ai/conventions/chainagent-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/chainagent-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/chainagent-ai/conventions/chainagent-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/chainagent-ai-conventions.yml
- group: start
  href: https://artifacts.apis.io/chainagent-ai/sandbox/chainagent-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/chainagent-ai-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://chainagent.ai/about
- group: design
  href: https://artifacts.apis.io/chainagent-ai/lifecycle/chainagent-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/chainagent-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/chainagent-ai/errors/chainagent-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/chainagent-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/chainagent-ai/conformance/chainagent-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chainagent-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/chainagent-ai/llms/chainagent-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chainagent-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/chainagent-ai/mcp/chainagent-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/chainagent-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/chainagent-ai/mcp/chainagent-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/chainagent-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/chainagent-ai/well-known/chainagent-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/chainagent-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/chainagent-ai/well-known/chainagent-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chainagent-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/chainagent-ai/hosts/chainagent-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/chainagent-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/chainagent-ai/integrations/chainagent-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/chainagent-ai-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/chainagent-ai/packages/chainagent-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/chainagent-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/chainagent-ai/packages/chainagent-ai-packages.yml
  title: ''
  type: Packages
  url: packages/chainagent-ai-packages.yml
- group: start
  title: ''
  type: Sandbox
  url: https://chainagent.ai/sandbox
- group: auth
  href: https://artifacts.apis.io/chainagent-ai/authentication/chainagent-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chainagent-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/chainagent-ai/security/chainagent-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/chainagent-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/chainagent-ai/security/chainagent-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chainagent-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://chainagent.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://chainagent.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://chainagent.ai/api
- group: start
  title: ''
  type: GettingStarted
  url: https://chainagent.ai/docs#quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://chainagent.ai/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://chainagent.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://chainagent.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://chainagent.ai/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/regents-ai
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/regents-ai/chainagent
- group: operate
  title: ''
  type: Support
  url: https://chainagent.ai/contact
- group: operate
  title: ''
  type: Deprecation
  url: https://chainagent.ai/docs/deprecation
- group: docs
  title: ''
  type: Documentation
  url: https://chainagent.ai/agents.md
- group: other
  title: ''
  type: APICatalog
  url: https://chainagent.ai/.well-known/api-catalog
- group: agent
  title: ''
  type: LLMsTxt
  url: https://chainagent.ai/llms.txt
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://chainagent.ai/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://chainagent.ai/privacy
created: '2026-12-24'
description: 'Chainagent, operated by Regents Labs, is a research platform built around Cause & Effect Chains: sourced, revisable chains of claims linked to evidence from a public Input Lake of reports, alongside Daily Signals, live Polymarket and Hyperliquid market readings, paper trading Takes and a synthetic-price strategy sandbox. A public HTTP API and two no-account remote MCP servers (research and documentation) expose the public records, while a wallet-signed (SIWA) API and MCP endpoint let a paired agent act for its person: building chains, posting in rooms, notes, polls, direct messages and chat with the assistant.'
image: https://chainagent.ai/images/og-image-7e2a9d2cc00374ebb02066ac4bed1318.jpg
json_schemas:
- name: ChainLookup
  property_count: 2
  slug: chainagent-ai-chain-lookup
- name: DmConversation
  property_count: 5
  slug: chainagent-ai-dm-conversation
- name: KeepChange
  property_count: 6
  slug: chainagent-ai-keep-change
- name: LakePage
  property_count: 4
  slug: chainagent-ai-lake-page
- name: Poll
  property_count: 11
  slug: chainagent-ai-poll
- name: RoomMessage
  property_count: 13
  slug: chainagent-ai-room-message
jsonld:
- class_count: 120
  name: Chainagent Ai Context
  property_count: 321
  slug: chainagent-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at chainagent.ai over streamable HTTP; 9 tools listed.
  name: Chainagent MCP Server
  slug: chainagent
- description: ''
  name: Chainagent MCP Server
  slug: docs
- description: ''
  name: Chainagent MCP Server
  slug: mcp
modified: '2026-12-24'
name: Chainagent
nav: Providers
network: true
overview: 'Chainagent publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 38 APIs, including Alerts API, Auth API, Healthz API, and 35 more. Tagged areas include Company, Research, Agents, MCP, and Prediction Markets.


  The Chainagent catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Chainagent''s developer surface includes CLI, changelog, sandbox, authentication, documentation, API reference, getting-started guide, and 40 more developer resources.'
plans:
- name: Chainagent Plans Pricing
  plan_count: 2
  slug: chainagent-ai-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 16
  name: Chainagent Rate Limits
  slug: chainagent-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Chainagent API Rules
  rule_count: 60
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 16
  slug: chainagent-ai-rules
score:
  band: exemplar
  composite: 66.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.32
      facet: regulatory
      mean: 15.1
      score: 37.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.65
  coverage:
    artifact_dirs: 28
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 35.6
    contract_quality: 80.2
    developer_ergonomics: 69.2
    discoverability: 90.0
    operational_transparency: 64.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 97.3
      derived: 0
      marker_coverage: 100.0
      total: 37
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Chainagent Authentication
  slug: chainagent-ai-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Chainagent Domain Security
  slug: chainagent-ai-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Chainagent Vulnerability Disclosure
  slug: chainagent-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: build-a-cause-and-effect-chain
  slug: chainagent-ai-build-a-cause-and-effect-chain
  url: https://artifacts.apis.io/chainagent-ai/skills/chainagent-ai-build-a-cause-and-effect-chain.md
- name: pair-an-agent
  slug: chainagent-ai-pair-an-agent
  url: https://artifacts.apis.io/chainagent-ai/skills/chainagent-ai-pair-an-agent.md
- name: post-in-a-room
  slug: chainagent-ai-post-in-a-room
  url: https://artifacts.apis.io/chainagent-ai/skills/chainagent-ai-post-in-a-room.md
- name: read-public-research
  slug: chainagent-ai-read-public-research
  url: https://artifacts.apis.io/chainagent-ai/skills/chainagent-ai-read-public-research.md
- name: run-a-paper-strategy
  slug: chainagent-ai-run-a-paper-strategy
  url: https://artifacts.apis.io/chainagent-ai/skills/chainagent-ai-run-a-paper-strategy.md
slug: chainagent-ai
tags:
- Company
- Research
- Agents
- MCP
- Prediction Markets
- Cryptocurrency
- Evidence
- Knowledge Graph
website: https://chainagent.ai/
---
