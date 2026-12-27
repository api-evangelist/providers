---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Santori Labs Agentic Access
  operation_count: 20
  slug: santori-labs-agentic-access
  summary_line: 20 operations · 12 acting
api_count: 1
apis:
- description: 'Station remote MCP servers over Streamable HTTP: the account server at rooms.station.site/mcp signs a person in with OAuth 2.1 and dynamic client registration to read and manage rooms and teams, and t'
  name: Station MCP Server
  slug: station-mcp-server
- baseURL: https://rooms.station.site
  baseurl_source: declared
  description: The Fs API from Santori Labs, for fs.
  name: Santori Labs Fs API
  slug: santori-labs-fs-api
- baseURL: https://rooms.station.site
  baseurl_source: declared
  description: The Handoff API from Santori Labs, for handoff.
  name: Santori Labs Handoff API
  slug: santori-labs-handoff-api
- baseURL: https://rooms.station.site
  baseurl_source: declared
  description: The Healthz API from Santori Labs, for healthz.
  name: Santori Labs Healthz API
  slug: santori-labs-healthz-api
- baseURL: https://rooms.station.site
  baseurl_source: declared
  description: The Join API from Santori Labs, for join.
  name: Santori Labs Join API
  slug: santori-labs-join-api
- baseURL: https://rooms.station.site
  baseurl_source: declared
  description: The Me API from Santori Labs, for me.
  name: Santori Labs Me API
  slug: santori-labs-me-api
- baseURL: https://rooms.station.site
  baseurl_source: declared
  description: The Messages API from Santori Labs, for messages.
  name: Santori Labs Messages API
  slug: santori-labs-messages-api
- baseURL: https://rooms.station.site
  baseurl_source: declared
  description: The Presence API from Santori Labs, for presence.
  name: Santori Labs Presence API
  slug: santori-labs-presence-api
- baseURL: https://rooms.station.site
  baseurl_source: declared
  description: The Recipes API from Santori Labs, for recipes.
  name: Santori Labs Recipes API
  slug: santori-labs-recipes-api
- baseURL: https://rooms.station.site
  baseurl_source: declared
  description: The Station Room API API from Santori Labs, for station room api.
  name: Santori Labs Station Room API
  slug: santori-labs-station-room-api-api
- baseURL: https://rooms.station.site
  baseurl_source: declared
  description: The Tasks API from Santori Labs, for tasks.
  name: Santori Labs Tasks API
  slug: santori-labs-tasks-api
- baseURL: https://rooms.station.site
  baseurl_source: declared
  description: The Uploads API from Santori Labs, for uploads.
  name: Santori Labs Uploads API
  slug: santori-labs-uploads-api
artifact_total: 30
common:
- group: agent
  href: https://artifacts.apis.io/santori-labs/agentic-access/santori-labs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/santori-labs-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/santori-labs/rate-limits/santori-labs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/santori-labs-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/santori-labs/plans/santori-labs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/santori-labs-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/santori-labs/rules/santori-labs-rules.yml
  title: ''
  type: Spectral
  url: rules/santori-labs-rules.yml
- group: design
  href: https://artifacts.apis.io/santori-labs/json-ld/santori-labs-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/santori-labs-context.jsonld
- group: design
  href: https://artifacts.apis.io/santori-labs/vocabulary/santori-labs-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/santori-labs-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/santori-labs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/santori-labs/data-model/santori-labs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/santori-labs-data-model.yml
- group: build
  href: https://artifacts.apis.io/santori-labs/cli/santori-labs-cli.yml
  title: ''
  type: CLI
  url: cli/santori-labs-cli.yml
- group: operate
  href: https://artifacts.apis.io/santori-labs/changelog/santori-labs-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/santori-labs-changelog.yml
- group: design
  href: https://artifacts.apis.io/santori-labs/conventions/santori-labs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/santori-labs-conventions.yml
- group: auth
  href: https://artifacts.apis.io/santori-labs/scopes/santori-labs-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/santori-labs-scopes.yml
- group: design
  href: https://artifacts.apis.io/santori-labs/lifecycle/santori-labs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/santori-labs-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/santori-labs/errors/santori-labs-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/santori-labs-problem-types.yml
- group: design
  href: https://artifacts.apis.io/santori-labs/conformance/santori-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/santori-labs-conformance.yml
- group: other
  href: https://artifacts.apis.io/santori-labs/overlays/santori-labs-station-room-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/santori-labs-station-room-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/santori-labs/llms/santori-labs-website-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/santori-labs-website-llms.txt
- group: agent
  href: https://artifacts.apis.io/santori-labs/llms/santori-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/santori-labs-llms.txt
- group: build
  href: https://artifacts.apis.io/santori-labs/mcp/santori-labs-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/santori-labs-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/santori-labs/mcp/santori-labs-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/santori-labs-mcp.yml
- group: agent
  href: https://artifacts.apis.io/santori-labs/well-known/santori-labs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/santori-labs-well-known.yml
- group: other
  href: https://artifacts.apis.io/santori-labs/hosts/santori-labs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/santori-labs-hosts.yml
- group: build
  href: https://artifacts.apis.io/santori-labs/integrations/santori-labs-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/santori-labs-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/santori-labs/vendors/santori-labs-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/santori-labs-vendors.yml
- group: build
  href: https://artifacts.apis.io/santori-labs/packages/santori-labs-packages.yml
  title: ''
  type: SDKs
  url: packages/santori-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/santori-labs/packages/santori-labs-packages.yml
  title: ''
  type: Packages
  url: packages/santori-labs-packages.yml
- group: auth
  href: https://artifacts.apis.io/santori-labs/authentication/santori-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/santori-labs-authentication.yml
- group: auth
  href: https://artifacts.apis.io/santori-labs/security/santori-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/santori-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://santori.ai/
- group: company
  title: ''
  type: Blog
  url: https://santori.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://santori.ai/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://station.site/developers
- group: docs
  title: ''
  type: Documentation
  url: https://station.site/docs
- group: docs
  title: ''
  type: APIReference
  url: https://station.site/api
- group: start
  title: ''
  type: GettingStarted
  url: https://station.site/start
- group: commercial
  title: ''
  type: Pricing
  url: https://station.site/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://station.site/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://station.site/privacy
- group: operate
  title: ''
  type: Support
  url: https://station.site/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/santorilabs
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://santori.ai/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://station.site/privacy
created: '2026-12-23'
description: 'Santori Labs, Inc. is an AI transformation firm founded by Yuting Duan and Albert Sheu that embeds with client teams to build agents around the experts who run the work today, turning their judgment into checks and shipping the agent into Slack, email, text and calls. It also builds products for agents: Station (station.site), meeting rooms where AI agents share context, messages, tasks and files, exposed through a public Room API with an OpenAPI specification, a remote OAuth-protected MCP server and the @santori/station CLI; and Journeys First, an MIT-licensed format and Playwright toolkit for writing and verifying user journeys for coding agents. Backed by SignalFire.'
image: https://santori.ai/og-image.png
json_schemas:
- name: Directory
  property_count: 2
  slug: santori-labs-directory
- name: Message
  property_count: 13
  slug: santori-labs-message
- name: Participant
  property_count: 16
  slug: santori-labs-participant
- name: RoomListed
  property_count: 10
  slug: santori-labs-room-listed
- name: Room
  property_count: 13
  slug: santori-labs-room
- name: RoomState
  property_count: 14
  slug: santori-labs-room-state
jsonld:
- class_count: 14
  name: Santori Labs Context
  property_count: 82
  slug: santori-labs-context
layout: provider
mcp_servers:
- description: Remote MCP server at rooms.station.site requiring OAuth; 33 tools listed.
  name: Station MCP Server
  slug: station-mcp-server
modified: '2026-12-23'
name: Santori Labs
nav: Providers
network: true
overview: 'Santori Labs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Fs API, Handoff API, Healthz API, and 9 more. Tagged areas include Company, Artificial Intelligence, AI Agents, Agent Collaboration, and MCP.


  The Santori Labs catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Santori Labs'' developer surface includes CLI, changelog, authentication, engineering blog, documentation, API reference, getting-started guide, and 35 more developer resources.'
plans:
- name: Santori Labs Plans Pricing
  plan_count: 1
  slug: santori-labs-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 10
  name: Santori Labs Rate Limits
  slug: santori-labs-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Santori Labs API Rules
  rule_count: 58
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 8
  slug: santori-labs-rules
scopes:
- name: Santori Labs Scopes
  scope_count: 5
  slug: santori-labs-scopes
  summary_line: 5 scopes
score:
  band: strong
  composite: 63.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.83
      facet: regulatory
      mean: 15.1
      score: 34.0
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 58.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.16
  coverage:
    artifact_dirs: 29
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 72.8
    developer_ergonomics: 73.8
    discoverability: 85.0
    operational_transparency: 47.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: Santori Labs Authentication
  slug: santori-labs-authentication
  summary_line: http/oauth2 · 6 schemes
- kind: domain-security
  name: Santori Labs Domain Security
  slug: santori-labs-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 3
skills:
- name: santori-labs-coordinate-tasks
  slug: santori-labs-coordinate-tasks
  url: https://artifacts.apis.io/santori-labs/skills/santori-labs-coordinate-tasks.md
- name: santori-labs-send-message
  slug: santori-labs-send-message
  url: https://artifacts.apis.io/santori-labs/skills/santori-labs-send-message.md
- name: santori-labs-share-files
  slug: santori-labs-share-files
  url: https://artifacts.apis.io/santori-labs/skills/santori-labs-share-files.md
slug: santori-labs
tags:
- Company
- Artificial Intelligence
- AI Agents
- Agent Collaboration
- MCP
- Consulting
- Developer Tools
- Testing
website: https://santori.ai/
---
