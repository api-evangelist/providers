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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: false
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
api_count: 1
apis:
- baseURL: https://disdex.io/api/v1
  baseurl_source: declared
  description: A free, open JSON API over the Disdex index of public Discord servers, users and bots. It supports searching and fetching servers and users, server activity and member history, index statistics, invit
  name: Disdex API
  slug: disdex-api
artifact_total: 17
common:
- group: operate
  href: https://artifacts.apis.io/disdex-io/rate-limits/disdex-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/disdex-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/disdex-io/plans/disdex-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/disdex-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/disdex-io/rules/disdex-io-rules.yml
  title: ''
  type: Spectral
  url: rules/disdex-io-rules.yml
- group: design
  href: https://artifacts.apis.io/disdex-io/json-ld/disdex-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/disdex-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/disdex-io/vocabulary/disdex-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/disdex-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/disdex-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/disdex-io/data-model/disdex-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/disdex-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/disdex-io/conventions/disdex-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/disdex-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/disdex-io/authentication/disdex-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/disdex-io-authentication.yml
- group: operate
  href: https://artifacts.apis.io/disdex-io/lifecycle/disdex-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/disdex-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/disdex-io/lifecycle/disdex-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/disdex-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/disdex-io/errors/disdex-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/disdex-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/disdex-io/conformance/disdex-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/disdex-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/disdex-io/overlays/disdex-io-disdex-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/disdex-io-disdex-api-overlay.yaml
- group: build
  href: https://artifacts.apis.io/disdex-io/mcp/disdex-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/disdex-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/disdex-io/mcp/disdex-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/disdex-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/disdex-io/hosts/disdex-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/disdex-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/disdex-io/integrations/disdex-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/disdex-io-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/disdex-io/security/disdex-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/disdex-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://disdex.io/
- group: docs
  title: ''
  type: Documentation
  url: https://disdex.io/api
- group: docs
  title: ''
  type: APIReference
  url: https://disdex.io/api.md
- group: company
  title: ''
  type: About
  url: https://disdex.io/about
- group: operate
  title: ''
  type: Support
  url: https://disdex.io/about#contact
- group: company
  title: ''
  type: Blog
  url: https://disdex.io/blog
- group: start
  title: ''
  type: Login
  url: https://disdex.io/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://disdex.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://disdex.io/privacy
- group: other
  title: ''
  type: X
  url: https://x.com/disdexio
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@disdexio
- group: other
  title: ''
  type: Reddit
  url: https://www.reddit.com/r/disdex
created: '2026-12-24'
description: Disdex is an independent search engine and statistics site for public Discord communities, not affiliated with or endorsed by Discord. It indexes public Discord servers found through invites posted online or submitted by users, continuously re-verifies invite links, and tracks member and online counts, growth and observed game activity. Disdex offers server search by name, ID, invite code or icon, rankings and lookup tools, a free open JSON API at https://disdex.io/api/v1 that needs no key, a Discord bot, and a remote MCP server for AI assistants.
image: https://disdex.io/icon.png
json_schemas:
- name: GetApiV1ServersServeridActivityResponse
  property_count: 2
  slug: disdex-io-get-api-v1-servers-serverid-activity-response
- name: GetApiV1ServersServeridHistoryResponse
  property_count: 2
  slug: disdex-io-get-api-v1-servers-serverid-history-response
- name: GetApiV1UsersResponse
  property_count: 2
  slug: disdex-io-get-api-v1-users-response
- name: GetApiV1UsersUseridHistoryResponse
  property_count: 2
  slug: disdex-io-get-api-v1-users-userid-history-response
- name: GetApiV1UsersUseridResponse
  property_count: 2
  slug: disdex-io-get-api-v1-users-userid-response
- name: PostApiV1InvitesRequest
  property_count: 1
  slug: disdex-io-post-api-v1-invites-request
jsonld:
- class_count: 6
  name: Disdex Io Context
  property_count: 3
  slug: disdex-io-context
layout: provider
mcp_servers:
- description: 'Official remote MCP server from Disdex. Free, no account or authentication; read-only tools to search public Discord servers, check invites, read server member history and index totals. Documented at '
  name: Disdex MCP Server
  slug: disdex-mcp-server
modified: '2026-12-24'
name: Disdex
nav: Providers
network: true
overview: 'Disdex is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Discord, Search, Community, and Social.


  The Disdex catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Disdex''s developer surface includes authentication, documentation, API reference, support, engineering blog, YouTube channel, and 25 more developer resources.'
plans:
- name: Disdex Plans Pricing
  plan_count: 1
  slug: disdex-io-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 5
  name: Disdex Rate Limits
  slug: disdex-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Disdex API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: disdex-io-rules
score:
  band: developing
  composite: 39.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 13.3
      score: 22.0
      weight: 0.15
    base: 38.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.66
  coverage:
    artifact_dirs: 25
    catalog_earned: 79.8
    catalog_earned_first_party: 20.0
    catalog_gap: 35.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 35.6
    contract_quality: 25.4
    developer_ergonomics: 36.6
    discoverability: 68.3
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
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Disdex Authentication
  slug: disdex-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Disdex Domain Security
  slug: disdex-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: check-discord-invite
  slug: disdex-io-check-discord-invite
  url: https://artifacts.apis.io/disdex-io/skills/disdex-io-check-discord-invite.md
- name: find-discord-servers
  slug: disdex-io-find-discord-servers
  url: https://artifacts.apis.io/disdex-io/skills/disdex-io-find-discord-servers.md
- name: track-discord-users
  slug: disdex-io-track-discord-users
  url: https://artifacts.apis.io/disdex-io/skills/disdex-io-track-discord-users.md
slug: disdex-io
tags:
- Company
- Discord
- Search
- Community
- Social
- Open Data
- MCP
website: https://disdex.io/
---
