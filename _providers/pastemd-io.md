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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Remote Model Context Protocol server (streamable HTTP) that lets AI assistants such as Claude Code, Claude Desktop, Cursor, VS Code and Windsurf get, list, create and update PasteMD documents and mana
  name: PasteMD MCP Server
  slug: pastemd-mcp-server
- baseURL: https://api.pastemd.io/api/v1
  baseurl_source: declared
  description: 'Bearer-token REST API for programmatic management of PasteMD documents and projects: create, list, read (by UUID or slug), update and delete documents and projects, plus profile and API usage statisti'
  name: PasteMD REST API
  slug: pastemd-io-api
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/pastemd-io/plans/pastemd-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pastemd-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pastemd-io/rules/pastemd-io-rules.yml
  title: ''
  type: Spectral
  url: rules/pastemd-io-rules.yml
- group: design
  href: https://artifacts.apis.io/pastemd-io/vocabulary/pastemd-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pastemd-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pastemd-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pastemd-io/conventions/pastemd-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pastemd-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/pastemd-io/authentication/pastemd-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pastemd-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pastemd-io/scopes/pastemd-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/pastemd-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/pastemd-io/conformance/pastemd-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pastemd-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pastemd-io/llms/pastemd-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pastemd-io-llms.txt
- group: build
  href: https://artifacts.apis.io/pastemd-io/mcp/pastemd-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/pastemd-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/pastemd-io/mcp/pastemd-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pastemd-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pastemd-io/well-known/pastemd-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pastemd-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/pastemd-io/hosts/pastemd-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pastemd-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/pastemd-io/integrations/pastemd-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pastemd-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pastemd-io/vendors/pastemd-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pastemd-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/pastemd-io/packages/pastemd-io-packages.yml
  title: ''
  type: SDKs
  url: packages/pastemd-io-packages.yml
- group: build
  href: https://artifacts.apis.io/pastemd-io/packages/pastemd-io-packages.yml
  title: ''
  type: Packages
  url: packages/pastemd-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/pastemd-io/security/pastemd-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pastemd-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pastemd.io/
- group: docs
  title: ''
  type: Documentation
  url: https://pastemd.io/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://pastemd.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pastemd.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pastemd.io/privacy
- group: company
  title: ''
  type: About
  url: https://pastemd.io/about
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://pastemd.io/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.pastemd.io/mcp
  - status: 200
    url: https://pastemd.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: PasteMD is a web platform for writing, previewing and instantly sharing Markdown, HTML and JSX documents via unique URLs, with password protection, expiring links, presentation mode, project-based team organization, inline comments and AI features (markdown conversion, document summaries and chat). Developers reach it through a bearer-token REST API at api.pastemd.io for documents and projects, a remote OAuth 2.1 MCP server for AI assistants such as Claude Code and Cursor, and a JetBrains IDE plugin. The JetBrains vendor record lists PasteMD in Yongin-si, Republic of Korea.
image: https://pastemd.io/opengraph-image?42bb61c0c77cfaee
layout: provider
mcp_servers:
- description: Official remote MCP server for PasteMD documents and projects, documented on the provider's MCP setup page and advertised in its llms.txt.
  name: PasteMD MCP Server
  slug: pastemd-mcp-server
modified: '2026-12-25'
name: PasteMD
nav: Providers
network: true
overview: 'PasteMD is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including REST API, and 1 more. Tagged areas include Company, Markdown, Documents, Document Sharing, and Collaboration.


  The PasteMD catalog on APIs.io includes 1 Spectral governance ruleset.


  PasteMD''s developer surface includes authentication, documentation, pricing, and 22 more developer resources.'
plans:
- name: PasteMD Plans Pricing
  plan_count: 2
  slug: pastemd-io-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: PasteMD Rate Limits
  slug: pastemd-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: PasteMD API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: pastemd-io-rules
scopes:
- name: PasteMD Scopes
  scope_count: 2
  slug: pastemd-io-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 30.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.31
      facet: regulatory
      mean: 15.1
      score: 30.5
      weight: 0.15
    base: 27.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.29
  coverage:
    artifact_dirs: 20
    catalog_earned: 50.8
    catalog_earned_first_party: 8.0
    catalog_gap: 64.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 13.5
    developer_ergonomics: 29.7
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    conformance: derived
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
    score: 30.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: PasteMD Authentication
  slug: pastemd-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: PasteMD Domain Security
  slug: pastemd-io-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 2
skills:
- name: pastemd-organize-project
  slug: pastemd-io-organize-project
  url: https://artifacts.apis.io/pastemd-io/skills/pastemd-io-organize-project.md
- name: pastemd-share-markdown-document
  slug: pastemd-io-share-markdown-document
  url: https://artifacts.apis.io/pastemd-io/skills/pastemd-io-share-markdown-document.md
slug: pastemd-io
tags:
- Company
- Markdown
- Documents
- Document Sharing
- Collaboration
- MCP
- Artificial Intelligence
- Developer Tools
website: https://pastemd.io/
---
