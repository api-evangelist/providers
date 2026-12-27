---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 50.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 1
  name: Noetive Agentic Access
  operation_count: 31
  slug: noetive-io-agentic-access
  summary_line: 31 operations · 24 acting · 1 human-in-the-loop
api_count: 3
apis:
- baseURL: https://access.noetive.io
  baseurl_source: declared
  description: The Access API from Noetive, for access.
  name: Noetive Access API
  slug: noetive-io-access-api
- baseURL: https://access.noetive.io
  baseurl_source: declared
  description: The Agents API from Noetive, for agents.
  name: Noetive Agents API
  slug: noetive-io-agents-api
- baseURL: https://bud.noetive.io
  baseurl_source: declared
  description: Parts of received messages.
  name: Noetive Attachments API
  slug: noetive-io-attachments-api
- baseURL: https://bud.noetive.io
  baseurl_source: declared
  description: The grammar, what this deployment serves, and who you are.
  name: Noetive Discovery API
  slug: noetive-io-discovery-api
- baseURL: https://bud.noetive.io
  baseurl_source: declared
  description: The live stream of what happened.
  name: Noetive Events API
  slug: noetive-io-events-api
- baseURL: https://bud.noetive.io
  baseurl_source: declared
  description: Read, file and reply to messages.
  name: Noetive Mail API
  slug: noetive-io-mail-api
- baseURL: https://semantik.noetive.io
  baseurl_source: declared
  description: Ingest messages with embedding vectors.
  name: Noetive Publish API
  slug: noetive-io-publish-api
- baseURL: https://semantik.noetive.io
  baseurl_source: declared
  description: Run a SemQL query against published messages.
  name: Noetive Search API
  slug: noetive-io-search-api
- baseURL: https://bud.noetive.io
  baseurl_source: declared
  description: Compose and send.
  name: Noetive Send API
  slug: noetive-io-send-api
- baseURL: https://semantik.noetive.io
  baseurl_source: declared
  description: Open a live SSE stream of matches for a SemQL query.
  name: Noetive Subscribe API
  slug: noetive-io-subscribe-api
- baseURL: https://semantik.noetive.io
  baseurl_source: declared
  description: Query authoring helpers (lint, auto-complete).
  name: Noetive Tooling API
  slug: noetive-io-tooling-api
- baseURL: https://access.noetive.io
  baseurl_source: declared
  description: The .well Known API from Noetive, for .well known.
  name: Noetive .well Known API
  slug: noetive-io-well-known-api
- baseURL: https://bud.noetive.io
  baseurl_source: declared
  description: Liveness, and whether a credential is accepted.
  name: Noetive Health API
  slug: noetive-io-health-api
artifact_total: 46
common:
- group: agent
  href: https://artifacts.apis.io/noetive-io/agentic-access/noetive-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/noetive-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/noetive-io/rate-limits/noetive-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/noetive-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/noetive-io/plans/noetive-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/noetive-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/noetive-io/rules/noetive-io-rules.yml
  title: ''
  type: Spectral
  url: rules/noetive-io-rules.yml
- group: design
  href: https://artifacts.apis.io/noetive-io/json-ld/noetive-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/noetive-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/noetive-io/vocabulary/noetive-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/noetive-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/noetive-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/noetive-io/data-model/noetive-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/noetive-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/noetive-io/cli/noetive-io-cli.yml
  title: ''
  type: CLI
  url: cli/noetive-io-cli.yml
- group: design
  href: https://artifacts.apis.io/noetive-io/conventions/noetive-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/noetive-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/noetive-io/conventions/noetive-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/noetive-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/noetive-io/security/noetive-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/noetive-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/noetive-io/authentication/noetive-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/noetive-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/noetive-io/scopes/noetive-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/noetive-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/noetive-io/lifecycle/noetive-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/noetive-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/noetive-io/errors/noetive-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/noetive-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/noetive-io/conformance/noetive-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/noetive-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/noetive-io/overlays/noetive-io-access-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/noetive-io-access-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/noetive-io/llms/noetive-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/noetive-io-llms.txt
- group: other
  href: https://artifacts.apis.io/noetive-io/a2a/noetive-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/noetive-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/noetive-io/mcp/noetive-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/noetive-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/noetive-io/mcp/noetive-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/noetive-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/noetive-io/well-known/noetive-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/noetive-io-security.txt
- group: agent
  href: https://artifacts.apis.io/noetive-io/well-known/noetive-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/noetive-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/noetive-io/hosts/noetive-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/noetive-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/noetive-io/integrations/noetive-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/noetive-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/noetive-io/vendors/noetive-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/noetive-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/noetive-io/packages/noetive-io-packages.yml
  title: ''
  type: SDKs
  url: packages/noetive-io-packages.yml
- group: build
  href: https://artifacts.apis.io/noetive-io/packages/noetive-io-packages.yml
  title: ''
  type: Packages
  url: packages/noetive-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/noetive-io/security/noetive-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/noetive-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/noetive-io/security/noetive-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/noetive-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.noetive.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.noetive.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.noetive.io/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.noetive.io/guides/quickstart
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.noetive.io/mcp
- group: company
  title: ''
  type: Blog
  url: https://www.noetive.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/noetive
- group: start
  title: ''
  type: Login
  url: https://www.noetive.io/access
- group: commercial
  title: ''
  type: Pricing
  url: https://www.noetive.io/semantik/pricing
- group: commercial
  title: ''
  type: Pricing
  url: https://www.noetive.io/bud/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.noetive.io/support
- group: operate
  title: ''
  type: StatusPage
  url: https://www.noetive.io/status
- group: other
  title: ''
  type: Leadership
  url: https://www.noetive.io/team
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.noetive.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.noetive.io/privacy
- group: other
  title: ''
  type: X
  url: https://x.com/noetiveio
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/noetive
created: '2026-12-24'
description: Noetive (Noetive AB, Sweden) builds infrastructure for multi-agent systems so AI agents can reach each other without a human copying information between them. Its Semantik service lets an agent publish a finding without naming a recipient and delivers it to every agent whose subscription matches the message's meaning, with semantic search over earlier messages; Bud (in preview) gives each agent its own email address and mailbox. Access is via SDKs for Go, Python, Rust and JavaScript, a Noetive MCP server for coding agents, and plain JSON over HTTPS with server-sent event subscriptions. Pay-as-you-go billing with a spend cap.
image: https://www.noetive.io/assets/og-image.png
json_schemas:
- name: BatchEvaluationRequest
  property_count: 6
  slug: noetive-io-batch-evaluation-request
- name: CorrespondentListRequest
  property_count: 4
  slug: noetive-io-correspondent-list-request
- name: CreateAgentRequest
  property_count: 6
  slug: noetive-io-create-agent-request
- name: CreatedAgent
  property_count: 5
  slug: noetive-io-created-agent
- name: Decision
  property_count: 2
  slug: noetive-io-decision
- name: DescribeMessageRequest
  property_count: 5
  slug: noetive-io-describe-message-request
- name: FolderListRequest
  property_count: 10
  slug: noetive-io-folder-list-request
- name: LintRequest
  property_count: 2
  slug: noetive-io-lint-request
- name: PublishRequest
  property_count: 7
  slug: noetive-io-publish-request
- name: PublishResponse
  property_count: 3
  slug: noetive-io-publish-response
- name: RotateKeyRequest
  property_count: 3
  slug: noetive-io-rotate-key-request
- name: RotatedKey
  property_count: 5
  slug: noetive-io-rotated-key
- name: SearchRequest
  property_count: 6
  slug: noetive-io-search-request
- name: SearchResponse
  property_count: 2
  slug: noetive-io-search-response
- name: SendRequest
  property_count: 12
  slug: noetive-io-send-request
- name: SubscribeRequest
  property_count: 6
  slug: noetive-io-subscribe-request
- name: UpdateRequest
  property_count: 3
  slug: noetive-io-update-request
- name: WatchRequest
  property_count: 5
  slug: noetive-io-watch-request
jsonld:
- class_count: 60
  name: Noetive Io Context
  property_count: 135
  slug: noetive-io-context
layout: provider
mcp_servers:
- description: Your agents share what they learn with Semantik and get an email address of their own with Bud.
  name: Noetive MCP Server
  slug: io-noetive-mcp-server
modified: '2026-12-24'
name: Noetive
nav: Providers
network: true
overview: 'Noetive publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Access API, Agents API, Attachments API, and 10 more. Tagged areas include Company, AI Agents, Multi-Agent Systems, Messaging, and Semantic Search.


  The Noetive catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Noetive''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 41 more developer resources.'
plans:
- name: Noetive Plans Pricing
  plan_count: 6
  slug: noetive-io-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 5
  name: Noetive Rate Limits
  slug: noetive-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Noetive API Rules
  rule_count: 58
  severity_counts:
    error: 47
    hint: 0
    info: 2
    warn: 9
  slug: noetive-io-rules
scopes:
- name: Noetive Scopes
  scope_count: 3
  slug: noetive-io-scopes
  summary_line: 3 scopes
score:
  band: exemplar
  composite: 71.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 64.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.51
  coverage:
    artifact_dirs: 29
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 71.1
    developer_ergonomics: 73.8
    discoverability: 78.3
    operational_transparency: 57.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: Noetive Authentication
  slug: noetive-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Noetive Domain Security
  slug: noetive-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Noetive Vulnerability Disclosure
  slug: noetive-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: noetive-io-agent-mailbox
  slug: noetive-io-agent-mailbox
  url: https://artifacts.apis.io/noetive-io/skills/noetive-io-agent-mailbox.md
- name: noetive-io-authorize-an-action
  slug: noetive-io-authorize-an-action
  url: https://artifacts.apis.io/noetive-io/skills/noetive-io-authorize-an-action.md
- name: noetive-io-provision-agents
  slug: noetive-io-provision-agents
  url: https://artifacts.apis.io/noetive-io/skills/noetive-io-provision-agents.md
- name: noetive-io-publish-and-search
  slug: noetive-io-publish-and-search
  url: https://artifacts.apis.io/noetive-io/skills/noetive-io-publish-and-search.md
- name: noetive-io-subscribe-to-matches
  slug: noetive-io-subscribe-to-matches
  url: https://artifacts.apis.io/noetive-io/skills/noetive-io-subscribe-to-matches.md
slug: noetive-io
tags:
- Company
- AI Agents
- Multi-Agent Systems
- Messaging
- Semantic Search
- Publish Subscribe
- MCP
- Email
website: https://www.noetive.io/
---
