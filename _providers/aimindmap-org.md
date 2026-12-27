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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 27.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote Streamable HTTP MCP server that lets an AI assistant create a mind map from a topic, text or web page, expand a node, ask the map a cited question, list maps and export a map as Markdown, OPML '
  name: AIMindMap.org MCP Server
  slug: aimindmap-org-mcp-server
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/aimindmap-org/plans/aimindmap-org-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aimindmap-org-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/aimindmap-org/conventions/aimindmap-org-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aimindmap-org-conventions.yml
- group: auth
  href: https://artifacts.apis.io/aimindmap-org/authentication/aimindmap-org-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aimindmap-org-authentication.yml
- group: auth
  href: https://artifacts.apis.io/aimindmap-org/scopes/aimindmap-org-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/aimindmap-org-scopes.yml
- group: design
  href: https://artifacts.apis.io/aimindmap-org/conformance/aimindmap-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aimindmap-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aimindmap-org/llms/aimindmap-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aimindmap-org-llms.txt
- group: agent
  href: https://artifacts.apis.io/aimindmap-org/mcp/aimindmap-org-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aimindmap-org-mcp.yml
- group: agent
  href: https://artifacts.apis.io/aimindmap-org/well-known/aimindmap-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aimindmap-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/aimindmap-org/hosts/aimindmap-org-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/aimindmap-org-hosts.yml
- group: build
  href: https://artifacts.apis.io/aimindmap-org/integrations/aimindmap-org-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/aimindmap-org-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/aimindmap-org/vendors/aimindmap-org-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/aimindmap-org-vendors.yml
- group: auth
  href: https://artifacts.apis.io/aimindmap-org/security/aimindmap-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aimindmap-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aimindmap.org
- group: docs
  title: ''
  type: Documentation
  url: https://aimindmap.org/mcp-server
- group: company
  title: ''
  type: Blog
  url: https://aimindmap.org/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://aimindmap.org/pricing
- group: operate
  title: ''
  type: Support
  url: https://aimindmap.org/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aimindmap.org/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aimindmap.org/terms-of-service
- group: other
  title: ''
  type: AITransparency
  url: https://aimindmap.org/support
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://aimindmap.org/privacy-policy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://aimindmap.org/acceptable-use
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://aimindmap.org/mcp
  - status: 401
    url: https://cdn.aimindmap.org/graphql
  - status: 401
    url: https://cdn.aimindmap.org/mcp
  - status: 200
    url: https://aimindmap.org
  reason: partner-login
  state: gated
created: '2026-12-24'
description: AIMindMap.org is an AI mind map maker that turns a topic, pasted notes, a PDF or other document, a web page or a YouTube transcript into an editable mind map in which every branch links back to the source passage it came from, with AI-added branches marked. Maps export to OPML, FreeMind, XMind, Markdown and PPTX. It runs a remote MCP server at https://aimindmap.org/mcp, secured with OAuth 2.1 (PKCE, dynamic client registration), that lets Claude, ChatGPT, Codex, Cursor, VS Code and Windsurf create, expand, query and export mind maps; usage is paid in credits.
image: https://aimindmap.org/og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at aimindmap.org over streamable HTTP requiring OAuth; 6 tools listed.
  name: AIMindMap.org MCP server
  slug: aimindmap-org-mcp-server
modified: '2026-12-24'
name: AIMindMap.org
nav: Providers
network: true
overview: 'AIMindMap.org is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Mind Mapping, MCP, and Productivity.


  AIMindMap.org''s developer surface includes authentication, documentation, engineering blog, pricing, support, and 17 more developer resources.'
plans:
- name: AIMindMap.org Plans Pricing
  plan_count: 10
  slug: aimindmap-org-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: AIMindMap.org Rate Limits
  slug: aimindmap-org-rate-limits
scopes:
- name: AIMindMap.org Scopes
  scope_count: 4
  slug: aimindmap-org-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 28.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 18.4
      score: 37.4
      weight: 0.15
    base: 25.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.33
  coverage:
    artifact_dirs: 14
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 37.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: AIMindMap.org Authentication
  slug: aimindmap-org-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: AIMindMap.org Domain Security
  slug: aimindmap-org-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aimindmap-org
tags:
- Company
- Artificial Intelligence
- Mind Mapping
- MCP
- Productivity
- Knowledge Management
- Education
- OAuth
website: https://aimindmap.org
---
