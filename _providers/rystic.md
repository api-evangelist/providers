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
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 57.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 66
  human_in_the_loop: 10
  name: Rystic Agentic Access
  operation_count: 123
  slug: rystic-agentic-access
  summary_line: 123 operations · 66 acting · 10 human-in-the-loop
api_count: 1
apis:
- description: A remote, unauthenticated MCP server that searches and reads Rystic's documentation as Markdown, for AI assistants that connect over streamable HTTP.
  name: Rystic Docs MCP
  slug: rystic-docs-mcp
- description: A public JSON endpoint listing the latest release of the Rystic CLI and of each simulator, used to pin a version.
  name: Rystic Releases API
  slug: rystic-releases-api
- baseURL: http://localhost:8080
  baseurl_source: declared
  description: Network latency, rejections and WebSocket drops. Needs the `faults` feature.
  name: Rystic Faults API
  slug: rystic-faults-api
- baseURL: http://localhost:8080
  baseurl_source: declared
  description: Served only to a caller on the same machine.
  name: Rystic Loopback API
  slug: rystic-loopback-api
- baseURL: http://localhost:8080
  baseurl_source: declared
  description: Identity, route list, the controls listing and reset. Every plan.
  name: Rystic Open API
  slug: rystic-open-api
- baseURL: http://localhost:8080
  baseurl_source: declared
  description: The market tape player.
  name: Rystic Replay API
  slug: rystic-replay-api
- baseURL: http://localhost:8080
  baseurl_source: declared
  description: List and load the named scenarios built into the simulator.
  name: Rystic Scenarios API
  slug: rystic-scenarios-api
- baseURL: http://localhost:8080
  baseurl_source: declared
  description: File URLs the simulator hands out in its own responses, gated by signature.
  name: Rystic Signed API
  slug: rystic-signed-api
- baseURL: http://localhost:8080
  baseurl_source: declared
  description: Seed state, set the clock and RNG, schedule events, run evaluation episodes.
  name: Rystic State Set API
  slug: rystic-state-set-api
- baseURL: http://localhost:8080
  baseurl_source: declared
  description: Read the simulator's state, logs and evaluation results.
  name: Rystic State View API
  slug: rystic-state-view-api
artifact_total: 27
common:
- group: agent
  href: https://artifacts.apis.io/rystic/agentic-access/rystic-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rystic-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/rystic/rate-limits/rystic-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rystic-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rystic/plans/rystic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rystic-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rystic/rules/rystic-rules.yml
  title: ''
  type: Spectral
  url: rules/rystic-rules.yml
- group: design
  href: https://artifacts.apis.io/rystic/json-ld/rystic-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rystic-context.jsonld
- group: design
  href: https://artifacts.apis.io/rystic/vocabulary/rystic-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rystic-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/rystic/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/rystic/data-model/rystic-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rystic-data-model.yml
- group: build
  href: https://artifacts.apis.io/rystic/cli/rystic-cli.yml
  title: ''
  type: CLI
  url: cli/rystic-cli.yml
- group: operate
  href: https://artifacts.apis.io/rystic/changelog/rystic-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/rystic-changelog.yml
- group: design
  href: https://artifacts.apis.io/rystic/conventions/rystic-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rystic-conventions.yml
- group: start
  href: https://artifacts.apis.io/rystic/sandbox/rystic-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/rystic-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/rystic/lifecycle/rystic-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/rystic-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/rystic/lifecycle/rystic-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rystic-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/rystic/errors/rystic-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/rystic-error-codes.yml
- group: design
  href: https://artifacts.apis.io/rystic/errors/rystic-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rystic-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rystic/conformance/rystic-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rystic-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rystic/llms/rystic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rystic-llms.txt
- group: other
  href: https://artifacts.apis.io/rystic/a2a/rystic-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/rystic-a2a.yml
- group: build
  href: https://artifacts.apis.io/rystic/mcp/rystic-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/rystic-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/rystic/mcp/rystic-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rystic-mcp.yml
- group: agent
  href: https://artifacts.apis.io/rystic/well-known/rystic-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rystic-well-known.yml
- group: other
  href: https://artifacts.apis.io/rystic/hosts/rystic-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rystic-hosts.yml
- group: build
  href: https://artifacts.apis.io/rystic/integrations/rystic-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/rystic-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/rystic/vendors/rystic-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rystic-vendors.yml
- group: build
  href: https://artifacts.apis.io/rystic/packages/rystic-packages.yml
  title: ''
  type: SDKs
  url: packages/rystic-packages.yml
- group: build
  href: https://artifacts.apis.io/rystic/packages/rystic-packages.yml
  title: ''
  type: Packages
  url: packages/rystic-packages.yml
- group: auth
  href: https://artifacts.apis.io/rystic/authentication/rystic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rystic-authentication.yml
- group: auth
  href: https://artifacts.apis.io/rystic/security/rystic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rystic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rystic.ai
- group: docs
  title: ''
  type: Documentation
  url: https://www.rystic.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.rystic.ai/docs/installation
- group: docs
  title: ''
  type: APIReference
  url: https://www.rystic.ai/docs/control-plane-reference
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.rystic.ai/docs/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.rystic.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.rystic.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://www.rystic.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rystic.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rystic.ai/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Rystic-Inc
- group: company
  title: ''
  type: About
  url: https://www.rystic.ai/about
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.rystic.ai/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.rystic.ai/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://www.rystic.ai/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://www.rystic.ai/privacy
created: '2026-12-23'
description: Rystic Inc. (San Francisco, Y Combinator F26) builds local, stateful simulators of the third-party APIs that agents and applications depend on, such as Stripe, GitHub, Slack, Linear, Kalshi, Okta and HubSpot, validated against the real services and safe to reset, seed, manipulate and break. Simulators run locally through the rystic CLI or Docker, and each one serves its vendor's API beside a documented control plane for seeding state, scenarios, clocks, fault injection, snapshots and inspection. Rystic also publishes a docs MCP server, a local MCP server for coding agents, an agent skill and an llms.txt index.
image: https://www.rystic.ai/opengraph-image?97fcab376a608b46
json_schemas:
- name: Call
  property_count: 24
  slug: rystic-call
- name: InjectEvent
  property_count: 7
  slug: rystic-inject-event
- name: RegisterInfo
  property_count: 12
  slug: rystic-register-info
- name: ReplayStatus
  property_count: 23
  slug: rystic-replay-status
- name: ScenarioDocument
  property_count: 8
  slug: rystic-scenario-document
- name: Version
  property_count: 30
  slug: rystic-version
jsonld:
- class_count: 51
  name: Rystic Context
  property_count: 263
  slug: rystic-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.rystic.ai.
  name: Rystic MCP servers
  slug: rystic-mcp-servers
modified: '2026-12-23'
name: Rystic
nav: Providers
network: true
overview: 'Rystic publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Faults API, Loopback API, Open API, and 7 more. Tagged areas include Company, API Simulation, Testing, Mocking, and AI Agents.


  The Rystic catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Rystic''s developer surface includes CLI, changelog, sandbox, authentication, documentation, getting-started guide, API reference, and 38 more developer resources.'
plans:
- name: Rystic Plans Pricing
  plan_count: 3
  slug: rystic-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 1
  name: Rystic Rate Limits
  slug: rystic-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Rystic API Rules
  rule_count: 54
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 11
  slug: rystic-rules
score:
  band: strong
  composite: 61.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.09
      facet: regulatory
      mean: 15.1
      score: 35.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.19
  coverage:
    artifact_dirs: 29
    catalog_earned: 77.8
    catalog_earned_first_party: 20.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 71.6
    developer_ergonomics: 66.9
    discoverability: 66.7
    operational_transparency: 45.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Rystic Authentication
  slug: rystic-authentication
  summary_line: apiKey · 4 schemes
- kind: domain-security
  name: Rystic Domain Security
  slug: rystic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: rystic-inject-faults
  slug: rystic-inject-faults
  url: https://artifacts.apis.io/rystic/skills/rystic-inject-faults.md
- name: rystic-reset-and-seed-test-run
  slug: rystic-reset-and-seed-test-run
  url: https://artifacts.apis.io/rystic/skills/rystic-reset-and-seed-test-run.md
- name: rystic-snapshot-and-restore
  slug: rystic-snapshot-and-restore
  url: https://artifacts.apis.io/rystic/skills/rystic-snapshot-and-restore.md
slug: rystic
tags:
- Company
- API Simulation
- Testing
- Mocking
- AI Agents
- Developer Tools
- MCP
website: https://rystic.ai
---
