---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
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
    auth_clarity: open
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 48.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: DDX for PostgreSQL Agentic Access
  operation_count: 109
  slug: ddx-io-agentic-access
  summary_line: 109 operations · 6 acting
api_count: 1
apis:
- description: 'Remote MCP server (Streamable HTTP and SSE, no key) for researching PostgreSQL: cited retrieval, keyword, hybrid and semantic search over mail, threads and messages, commit and code history, call grap'
  name: DDX for PostgreSQL MCP Server
  slug: ddx-io-mcp-server
- baseURL: https://pg.ddx.io
  baseurl_source: declared
  description: PostgreSQL buildfarm animals and runs
  name: DDX for PostgreSQL Buildfarm API
  slug: ddx-io-buildfarm-api
- baseURL: https://pg.ddx.io
  baseurl_source: declared
  description: iCalendar feeds of community events, schedules, releases, people and teams
  name: DDX for PostgreSQL Calendars API
  slug: ddx-io-calendars-api
- baseURL: https://pg.ddx.io
  baseurl_source: declared
  description: The postgres source at any commit, from the code-history index
  name: DDX for PostgreSQL Code API
  slug: ddx-io-code-api
- baseURL: https://pg.ddx.io
  baseurl_source: declared
  description: Commitfest entries (PostgreSQL patch tracker)
  name: DDX for PostgreSQL Commitfest API
  slug: ddx-io-commitfest-api
- baseURL: https://pg.ddx.io
  baseurl_source: declared
  description: The community API from DDX for PostgreSQL, for community.
  name: DDX for PostgreSQL Community API
  slug: ddx-io-community-api
- baseURL: https://pg.ddx.io
  baseurl_source: declared
  description: Atom and RSS feeds
  name: DDX for PostgreSQL Feeds API
  slug: ddx-io-feeds-api
- baseURL: https://pg.ddx.io
  baseurl_source: declared
  description: Git smart-HTTP transport (one commit per message, sha1(Message-ID) paths)
  name: DDX for PostgreSQL Git API
  slug: ddx-io-git-api
- baseURL: https://pg.ddx.io
  baseurl_source: declared
  description: Inbox metadata and informational pages
  name: DDX for PostgreSQL Inbox API
  slug: ddx-io-inbox-api
- baseURL: https://pg.ddx.io
  baseurl_source: declared
  description: The mail API from DDX for PostgreSQL, for mail.
  name: DDX for PostgreSQL Mail API
  slug: ddx-io-mail-api
- baseURL: https://pg.ddx.io
  baseurl_source: declared
  description: Single-message and thread retrieval
  name: DDX for PostgreSQL Messages API
  slug: ddx-io-messages-api
- baseURL: https://pg.ddx.io
  baseurl_source: declared
  description: Health and MCP control plane
  name: DDX for PostgreSQL Ops API
  slug: ddx-io-ops-api
- baseURL: https://pg.ddx.io
  baseurl_source: declared
  description: Inbox search and listing
  name: DDX for PostgreSQL Search API
  slug: ddx-io-search-api
- baseURL: https://pg.ddx.io
  baseurl_source: declared
  description: The Graph QL API from DDX for PostgreSQL, for graph ql.
  name: DDX for PostgreSQL Graph QL API
  slug: ddx-io-graph-ql-api
artifact_total: 33
common:
- group: build
  href: https://artifacts.apis.io/ddx-io/integrations/ddx-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/ddx-io-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/ddx-io/agentic-access/ddx-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ddx-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/ddx-io/rate-limits/ddx-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ddx-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ddx-io/plans/ddx-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ddx-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ddx-io/rules/ddx-io-rules.yml
  title: ''
  type: Spectral
  url: rules/ddx-io-rules.yml
- group: design
  href: https://artifacts.apis.io/ddx-io/json-ld/ddx-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ddx-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/ddx-io/vocabulary/ddx-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ddx-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ddx-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ddx-io/data-model/ddx-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ddx-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/ddx-io/conventions/ddx-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ddx-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/ddx-io/authentication/ddx-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ddx-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/ddx-io/lifecycle/ddx-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ddx-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ddx-io/errors/ddx-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ddx-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ddx-io/conformance/ddx-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ddx-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/ddx-io/overlays/ddx-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ddx-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/ddx-io/llms/ddx-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ddx-io-llms.txt
- group: build
  href: https://artifacts.apis.io/ddx-io/mcp/ddx-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/ddx-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/ddx-io/mcp/ddx-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ddx-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/ddx-io/well-known/ddx-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ddx-io-security.txt
- group: auth
  href: https://artifacts.apis.io/ddx-io/well-known/ddx-io-ddx-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ddx-io-ddx-security.txt
- group: agent
  href: https://artifacts.apis.io/ddx-io/well-known/ddx-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ddx-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/ddx-io/hosts/ddx-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ddx-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/ddx-io/vendors/ddx-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ddx-io-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://pg.ddx.io/status
- group: auth
  title: ''
  type: Security
  url: https://pg.ddx.io/security
- group: company
  title: ''
  type: Website
  url: https://pg.ddx.io/
- group: auth
  href: https://artifacts.apis.io/ddx-io/security/ddx-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ddx-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ddx-io/security/ddx-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ddx-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://pg.ddx.io/how-to
- group: docs
  title: ''
  type: APIReference
  url: https://pg.ddx.io/api
- group: operate
  title: ''
  type: Support
  url: https://pg.ddx.io/contact
- group: build
  title: ''
  type: SourceCode
  url: https://codeberg.org/ddx
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pg.ddx.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pg.ddx.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://pg.ddx.io/privacy
- group: company
  title: ''
  type: About
  url: https://pg.ddx.io/about
created: '2026-12-24'
description: 'DDX for PostgreSQL (The Database Development neXus: for PostgreSQL), served at pg.ddx.io and billed as ''the PostgreSQL community''s memory'', is a free, read-only archive and intelligence service that mirrors the PostgreSQL community''s public mailing lists since 1991, the postgres git history and ecosystem repositories, commitfest, buildfarm, docs and wiki, and cross-links them so a commit leads to the thread that argued for it. It is built for agents and people with no login and no API key: a remote MCP server, a public-inbox-compatible REST API described in OpenAPI 3.1, a GraphQL endpoint, and NNTP, IMAP, POP3 and Git access. The open-source server (agora) is published on Codeberg.'
image: https://pg.ddx.io/apple-touch-icon.png
json_schemas:
- name: CalendarBundle
  property_count: 7
  slug: ddx-io-calendar-bundle
- name: Definition
  property_count: 16
  slug: ddx-io-definition
- name: FirstRelease
  property_count: 12
  slug: ddx-io-first-release
- name: GraphFeature
  property_count: 22
  slug: ddx-io-graph-feature
- name: Inbox
  property_count: 11
  slug: ddx-io-inbox
- name: Timeline
  property_count: 3
  slug: ddx-io-timeline
jsonld:
- class_count: 27
  name: Ddx Io Context
  property_count: 186
  slug: ddx-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at pg.ddx.io; 131 tools listed.
  name: DDX for PostgreSQL MCP Server
  slug: pg-ddx-io
modified: '2026-12-24'
name: DDX for PostgreSQL
nav: Providers
network: true
overview: 'DDX for PostgreSQL publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Buildfarm API, Calendars API, Code API, and 11 more. Tagged areas include PostgreSQL, Mailing Lists, Archives, Search, and MCP.


  The DDX for PostgreSQL catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  DDX for PostgreSQL''s developer surface includes authentication, documentation, API reference, support, and 32 more developer resources.'
plans:
- name: DDX for PostgreSQL Plans Pricing
  plan_count: 1
  slug: ddx-io-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 4
  name: DDX for PostgreSQL Rate Limits
  slug: ddx-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: DDX for PostgreSQL API Rules
  rule_count: 54
  severity_counts:
    error: 41
    hint: 0
    info: 3
    warn: 10
  slug: ddx-io-rules
score:
  band: developing
  composite: 52.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.93
      facet: regulatory
      mean: 15.1
      score: 34.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.64
  coverage:
    artifact_dirs: 26
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 72.8
    developer_ergonomics: 34.3
    discoverability: 85.0
    operational_transparency: 57.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 13
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: DDX for PostgreSQL Authentication
  slug: ddx-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: DDX for PostgreSQL Domain Security
  slug: ddx-io-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: DDX for PostgreSQL Vulnerability Disclosure
  slug: ddx-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: ddx-io-check-service-health
  slug: ddx-io-check-service-health
  url: https://artifacts.apis.io/ddx-io/skills/ddx-io-check-service-health.md
- name: ddx-io-follow-a-mailing-list
  slug: ddx-io-follow-a-mailing-list
  url: https://artifacts.apis.io/ddx-io/skills/ddx-io-follow-a-mailing-list.md
- name: ddx-io-research-a-mailing-list-thread
  slug: ddx-io-research-a-mailing-list-thread
  url: https://artifacts.apis.io/ddx-io/skills/ddx-io-research-a-mailing-list-thread.md
- name: ddx-io-trace-a-commit-to-its-discussion
  slug: ddx-io-trace-a-commit-to-its-discussion
  url: https://artifacts.apis.io/ddx-io/skills/ddx-io-trace-a-commit-to-its-discussion.md
slug: ddx-io
tags:
- PostgreSQL
- Mailing Lists
- Archives
- Search
- MCP
- GraphQL
- Open Source
- Developer Tools
- Code Intelligence
- Database
website: https://pg.ddx.io/
---
