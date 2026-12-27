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
    cli: full
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 50.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://mydrops.io/api/v1
  baseurl_source: declared
  description: Search, read, save and organize drops (links, notes and files) in a MyDrops workspace from scripts, n8n or Zapier, with an mdk_ API key in the Authorization or X-API-Key header. Contract generated fro
  name: MyDrops API
  slug: mydrops-io-api
- description: 'Remote Streamable HTTP MCP server that lets ChatGPT, Gemini, Claude, Cursor and other MCP clients search, read and save drops; sign in with OAuth 2.1 (dynamic registration) or send a Bearer mdk_ key. '
  name: MyDrops MCP Server
  slug: mydrops-mcp-server
artifact_total: 19
common:
- group: operate
  href: https://artifacts.apis.io/mydrops-io/rate-limits/mydrops-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mydrops-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mydrops-io/plans/mydrops-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mydrops-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mydrops-io/rules/mydrops-io-rules.yml
  title: ''
  type: Spectral
  url: rules/mydrops-io-rules.yml
- group: design
  href: https://artifacts.apis.io/mydrops-io/json-ld/mydrops-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mydrops-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/mydrops-io/vocabulary/mydrops-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mydrops-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mydrops-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mydrops-io/data-model/mydrops-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mydrops-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/mydrops-io/cli/mydrops-io-cli.yml
  title: ''
  type: CLI
  url: cli/mydrops-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/mydrops-io/changelog/mydrops-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mydrops-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/mydrops-io/conventions/mydrops-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/mydrops-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/mydrops-io/conventions/mydrops-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mydrops-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/mydrops-io/security/mydrops-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/mydrops-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mydrops-io/authentication/mydrops-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mydrops-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mydrops-io/scopes/mydrops-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/mydrops-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/mydrops-io/lifecycle/mydrops-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mydrops-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mydrops-io/errors/mydrops-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/mydrops-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/mydrops-io/conformance/mydrops-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mydrops-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mydrops-io/llms/mydrops-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mydrops-io-llms.txt
- group: build
  href: https://artifacts.apis.io/mydrops-io/mcp/mydrops-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/mydrops-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/mydrops-io/mcp/mydrops-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mydrops-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/mydrops-io/well-known/mydrops-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mydrops-io-security.txt
- group: agent
  href: https://artifacts.apis.io/mydrops-io/well-known/mydrops-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mydrops-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/mydrops-io/hosts/mydrops-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mydrops-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/mydrops-io/integrations/mydrops-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/mydrops-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/mydrops-io/vendors/mydrops-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mydrops-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/mydrops-io/packages/mydrops-io-packages.yml
  title: ''
  type: SDKs
  url: packages/mydrops-io-packages.yml
- group: build
  href: https://artifacts.apis.io/mydrops-io/packages/mydrops-io-packages.yml
  title: ''
  type: Packages
  url: packages/mydrops-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/mydrops-io/security/mydrops-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mydrops-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mydrops-io/security/mydrops-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mydrops-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mydrops.io/
- group: docs
  title: ''
  type: Documentation
  url: https://mydrops.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://mydrops.io/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://mydrops.io/docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://mydrops.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mydrops-io
- group: commercial
  title: ''
  type: Pricing
  url: https://mydrops.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://mydrops.io/auth/register
- group: start
  title: ''
  type: Login
  url: https://mydrops.io/auth/login
- group: operate
  title: ''
  type: Support
  url: https://mydrops.io/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mydrops.io/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mydrops.io/legal/privacy-policy
- group: other
  title: ''
  type: APICatalog
  url: https://mydrops.io/.well-known/api-catalog
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://mydrops.io/legal/privacy-policy
- group: other
  title: ''
  type: ExitAssistance
  url: https://mydrops.io/docs/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://mydrops.io/mcp
  - status: 200
    url: https://mydrops.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: MyDrops is a shared library for links, posts, notes, screenshots and files that files and tags what you save and makes it searchable by AI agents. It is operated by Ridio Limited (UK) and exposes the same library through a REST API at https://mydrops.io/api/v1 (API key or OAuth), a remote MCP server at https://mydrops.io/mcp with OAuth 2.1 dynamic registration, a local stdio MCP package, the mydrops CLI and published Agent Skills for Claude Code, Codex, Cursor and other agents.
image: https://mydrops.io/images/mydrops-mark-256.png
json_schemas:
- name: GetDropsIdRelatedResponse
  property_count: 3
  slug: mydrops-io-get-drops-id-related-response
- name: GetDropsResponse
  property_count: 4
  slug: mydrops-io-get-drops-response
- name: GetResurfaceResponse
  property_count: 3
  slug: mydrops-io-get-resurface-response
- name: GetSearchResponse
  property_count: 3
  slug: mydrops-io-get-search-response
- name: PostDropsRequest
  property_count: 4
  slug: mydrops-io-post-drops-request
- name: PostDropsResponse
  property_count: 3
  slug: mydrops-io-post-drops-response
jsonld:
- class_count: 27
  name: Mydrops Io Context
  property_count: 30
  slug: mydrops-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mydrops.io over streamable HTTP requiring OAuth; 21 tools listed.
  name: MyDrops MCP Server
  slug: mydrops
modified: '2026-12-25'
name: MyDrops
nav: Providers
network: true
overview: 'MyDrops is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Bookmarks, Knowledge Management, AI Memory, and MCP.


  The MyDrops catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MyDrops'' developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 37 more developer resources.'
plans:
- name: MyDrops Plans Pricing
  plan_count: 4
  slug: mydrops-io-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 5
  name: MyDrops Rate Limits
  slug: mydrops-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: MyDrops API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: mydrops-io-rules
scopes:
- name: MyDrops Scopes
  scope_count: 3
  slug: mydrops-io-scopes
  summary_line: 3 scopes
score:
  band: strong
  composite: 58.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.71
      facet: regulatory
      mean: 15.1
      score: 46.5
      weight: 0.15
    base: 53.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.43
  coverage:
    artifact_dirs: 27
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 69.8
    discoverability: 85.0
    operational_transparency: 57.1
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 46.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: MyDrops Authentication
  slug: mydrops-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: MyDrops Domain Security
  slug: mydrops-io-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: MyDrops Vulnerability Disclosure
  slug: mydrops-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: mydrops-io-find-and-cite
  slug: mydrops-io-find-and-cite
  url: https://artifacts.apis.io/mydrops-io/skills/mydrops-io-find-and-cite.md
- name: mydrops-io-save-and-file
  slug: mydrops-io-save-and-file
  url: https://artifacts.apis.io/mydrops-io/skills/mydrops-io-save-and-file.md
slug: mydrops-io
tags:
- Company
- Bookmarks
- Knowledge Management
- AI Memory
- MCP
- Agents
- Read-it-Later
- Search
website: https://mydrops.io/
---
