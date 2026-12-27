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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 72.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 2
  name: Beepy Agentic Access
  operation_count: 26
  slug: beepy-io-agentic-access
  summary_line: 26 operations · 12 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: A hosted remote MCP server that lets an AI agent send posts to its own Beepy channel, ask the user questions and wait for the answer, resolve what it sent and show a status line, after an Owner or Adm
  name: Beepy MCP Server
  slug: beepy-mcp-server
- baseURL: https://api.beepy.io
  baseurl_source: declared
  description: A question with options; the first answer wins.
  name: Beepy Asks API
  slug: beepy-io-asks-api
- baseURL: https://api.beepy.io
  baseurl_source: declared
  description: Channels are created in the web dashboard; keys read them.
  name: Beepy Channels API
  slug: beepy-io-channels-api
- baseURL: https://api.beepy.io
  baseurl_source: declared
  description: 'Beepy Connect — for a platform’s server with a Connect server key: links, connections. Sending uses Posts and Asks with `connection_id`.'
  name: Beepy Connect API
  slug: beepy-io-connect-api
- baseURL: https://api.beepy.io
  baseurl_source: declared
  description: The calling key.
  name: Beepy Key API
  slug: beepy-io-key-api
- baseURL: https://api.beepy.io
  baseurl_source: declared
  description: One record per post; pushes go to every recipient device.
  name: Beepy Posts API
  slug: beepy-io-posts-api
- baseURL: https://api.beepy.io
  baseurl_source: declared
  description: 'Progress of a deploy, CI run or long job: one post updated in place.'
  name: Beepy Runs API
  slug: beepy-io-runs-api
- baseURL: https://api.beepy.io
  baseurl_source: declared
  description: '`beepy login`: the Beepy CLI signs in through the browser (OAuth 2.1 authorization code + PKCE, RFC 8252 for a native app) and receives an **API key whose channel list holds one new channel** (an ordi'
  name: Beepy Sign In API
  slug: beepy-io-sign-in-api
artifact_total: 27
asyncapis:
- description: ''
  name: Beepy Io Webhooks
  slug: beepy-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/beepy-io/agentic-access/beepy-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/beepy-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/beepy-io/rate-limits/beepy-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/beepy-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/beepy-io/plans/beepy-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/beepy-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/beepy-io/rules/beepy-io-rules.yml
  title: ''
  type: Spectral
  url: rules/beepy-io-rules.yml
- group: design
  href: https://artifacts.apis.io/beepy-io/json-ld/beepy-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/beepy-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/beepy-io/vocabulary/beepy-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/beepy-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/beepy-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/beepy-io/asyncapi/beepy-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/beepy-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/beepy-io/data-model/beepy-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/beepy-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/beepy-io/cli/beepy-io-cli.yml
  title: ''
  type: CLI
  url: cli/beepy-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/beepy-io/changelog/beepy-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/beepy-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/beepy-io/conventions/beepy-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/beepy-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/beepy-io/conventions/beepy-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/beepy-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/beepy-io/sandbox/beepy-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/beepy-io-sandbox.yml
- group: design
  href: https://artifacts.apis.io/beepy-io/lifecycle/beepy-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/beepy-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/beepy-io/errors/beepy-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/beepy-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/beepy-io/conformance/beepy-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/beepy-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/beepy-io/llms/beepy-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/beepy-io-llms.txt
- group: build
  href: https://artifacts.apis.io/beepy-io/mcp/beepy-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/beepy-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/beepy-io/mcp/beepy-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/beepy-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/beepy-io/well-known/beepy-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/beepy-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/beepy-io/hosts/beepy-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/beepy-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/beepy-io/integrations/beepy-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/beepy-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/beepy-io/vendors/beepy-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/beepy-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/beepy-io/packages/beepy-io-packages.yml
  title: ''
  type: SDKs
  url: packages/beepy-io-packages.yml
- group: build
  href: https://artifacts.apis.io/beepy-io/packages/beepy-io-packages.yml
  title: ''
  type: Packages
  url: packages/beepy-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/beepy-io/authentication/beepy-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/beepy-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://beepy.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.beepy.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.beepy.io/api
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.beepy.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.beepy.io/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.beepy.io/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/beepyio
- group: start
  title: ''
  type: Login
  url: https://app.beepy.io
- group: start
  title: ''
  type: SignUp
  url: https://app.beepy.io/sign-up
- group: commercial
  title: ''
  type: Pricing
  url: https://beepy.io/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://beepy.io/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://beepy.io/terms/
- group: operate
  title: ''
  type: Support
  url: https://beepy.io/support/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.beepy.io/
- group: other
  title: ''
  type: Subprocessors
  url: https://beepy.io/legal/subprocessors/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://beepy.io/privacy/
- group: other
  title: ''
  type: DataResidency
  url: https://beepy.io/privacy/
- group: auth
  href: https://artifacts.apis.io/beepy-io/security/beepy-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beepy-io-domain-security.yml
created: '2026-12-24'
description: 'Beepy, operated by Joystery Ltd in the United Kingdom, is a notification assistant: servers, CI jobs, scripts, the Beepy CLI and AI agents send posts (notifications) and asks (questions that wait for an answer) to channels, and the people in a channel receive them in the Beepy mobile app and answer from their phone. The public HTTP API sends and resolves posts, asks questions and waits for answers, reports long-running jobs as runs, and signs webhook events; Beepy Connect lets other platforms send to people who link their own Beepy, and a hosted MCP server lets AI agents post and ask for approval.'
image: https://beepy.io/og/home.a5e0b748.png
json_schemas:
- name: AskCreate
  property_count: 19
  slug: beepy-io-ask-create
- name: Ask
  property_count: 23
  slug: beepy-io-ask
- name: CliTokenAnswer
  property_count: 10
  slug: beepy-io-cli-token-answer
- name: KeyInfo
  property_count: 19
  slug: beepy-io-key-info
- name: PostCreate
  property_count: 15
  slug: beepy-io-post-create
- name: Post
  property_count: 25
  slug: beepy-io-post
jsonld:
- class_count: 53
  name: Beepy Io Context
  property_count: 141
  slug: beepy-io-context
layout: provider
mcp_servers:
- description: 'Hosted MCP server for AI agents: post to its own channel, ask the user and wait for the answer, resolve, set a status line. One OAuth consent by a workspace Owner or Admin; the agent needs no API key.'
  name: Beepy MCP Server
  slug: beepy-mcp-server
modified: '2026-12-24'
name: Beepy
nav: Providers
network: true
overview: 'Beepy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Asks API, Channels API, Connect API, and 5 more. Tagged areas include Company, Notification, Push Notifications, Approvals, and Human-in-the-loop.


  The Beepy catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Beepy''s developer surface includes CLI, changelog, sandbox, authentication, documentation, API reference, getting-started guide, and 38 more developer resources.'
plans:
- name: Beepy Plans Pricing
  plan_count: 7
  slug: beepy-io-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 5
  name: Beepy Rate Limits
  slug: beepy-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Beepy API Rules
  rule_count: 61
  severity_counts:
    error: 50
    hint: 0
    info: 6
    warn: 5
  slug: beepy-io-rules
score:
  band: exemplar
  composite: 73.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.88
      facet: regulatory
      mean: 15.1
      score: 34.3
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 66.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.03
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
    contract_quality: 75.1
    developer_ergonomics: 83.7
    discoverability: 75.0
    operational_transparency: 69.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: Beepy Authentication
  slug: beepy-io-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: Beepy Domain Security
  slug: beepy-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: beepy-ask-and-wait
  slug: beepy-io-ask-and-wait
  url: https://artifacts.apis.io/beepy-io/skills/beepy-io-ask-and-wait.md
- name: beepy
  slug: beepy-io-provider-skill
  url: https://artifacts.apis.io/beepy-io/skills/beepy-io-provider-skill.md
- name: beepy-send-and-resolve-post
  slug: beepy-io-send-and-resolve-post
  url: https://artifacts.apis.io/beepy-io/skills/beepy-io-send-and-resolve-post.md
- name: beepy-track-a-run
  slug: beepy-io-track-a-run
  url: https://artifacts.apis.io/beepy-io/skills/beepy-io-track-a-run.md
slug: beepy-io
tags:
- Company
- Notification
- Push Notifications
- Approvals
- Human-in-the-loop
- MCP
- Webhook
- Developer Tools
- AI Agents
- Mobile
website: https://beepy.io/
---
