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
    mcp_registry_listing: hosted
    mcp_server: verified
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server for a Pocket Archive account. Agents search and read documents and their extracted details, download originals, upload PDF/JPEG/PNG/HEIC files, edit and trash or r
  name: Pocket Archive MCP Server
  slug: pocket-archive-mcp-server
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/pocketarchive-io/plans/pocketarchive-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pocketarchive-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/pocketarchive-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pocketarchive-io/conventions/pocketarchive-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pocketarchive-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/pocketarchive-io/authentication/pocketarchive-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pocketarchive-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pocketarchive-io/scopes/pocketarchive-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/pocketarchive-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/pocketarchive-io/conformance/pocketarchive-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pocketarchive-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pocketarchive-io/llms/pocketarchive-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pocketarchive-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/pocketarchive-io/mcp/pocketarchive-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pocketarchive-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pocketarchive-io/well-known/pocketarchive-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pocketarchive-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/pocketarchive-io/hosts/pocketarchive-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pocketarchive-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/pocketarchive-io/integrations/pocketarchive-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pocketarchive-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pocketarchive-io/vendors/pocketarchive-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pocketarchive-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/pocketarchive-io/security/pocketarchive-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pocketarchive-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pocketarchive.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.pocketarchive.io/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://www.pocketarchive.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.pocketarchive.io/sign-up
- group: start
  title: ''
  type: Login
  url: https://www.pocketarchive.io/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pocketarchive.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pocketarchive.io/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.pocketarchive.io/contact
- group: company
  title: ''
  type: About
  url: https://www.pocketarchive.io/about
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.pocketarchive.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://www.pocketarchive.io/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://www.pocketarchive.io/terms
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.pocketarchive.io/mcp
  - status: 200
    url: https://pocketarchive.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: Pocket Archive is a private document archive for personal records such as receipts, warranties, contracts, statements and tax documents, built by XIA TECHNOLOGIES LTD. of Markham, Ontario, Canada. It reads uploaded PDFs and photos with text recognition, extracts details such as store, date, total and line items, and answers questions with a link to the original page. Its developer surface is a remote MCP server at https://api.pocketarchive.io/mcp (Streamable HTTP, OAuth with PKCE and dynamic client registration) that lets Claude, ChatGPT, Codex, Cursor and other MCP apps search, upload, organize and follow up on a user's documents with read-only or read-and-change access.
image: https://www.pocketarchive.io/apple-touch-icon.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.pocketarchive.io over streamable HTTP requiring OAuth; 54 tools listed.
  name: Pocket Archive MCP Server
  slug: pocket-archive
modified: '2026-12-25'
name: Pocket Archive
nav: Providers
network: true
overview: 'Pocket Archive is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Document Management, Receipts, OCR, and Personal Finance.


  Pocket Archive''s developer surface includes authentication, documentation, pricing, signup flow, support, and 20 more developer resources.'
plans:
- name: Pocket Archive Plans Pricing
  plan_count: 2
  slug: pocketarchive-io-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: Pocket Archive Rate Limits
  slug: pocketarchive-io-rate-limits
scopes:
- name: Pocket Archive Scopes
  scope_count: 2
  slug: pocketarchive-io-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 31.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    base: 27.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.23
  coverage:
    artifact_dirs: 15
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 75.0
    operational_transparency: 4.8
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Pocket Archive Authentication
  slug: pocketarchive-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Pocket Archive Domain Security
  slug: pocketarchive-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: pocket-archive
  slug: pocketarchive-io-pocket-archive
  url: https://artifacts.apis.io/pocketarchive-io/skills/pocketarchive-io-pocket-archive.md
slug: pocketarchive-io
tags:
- Company
- Document Management
- Receipts
- OCR
- Personal Finance
- MCP
- AI Agents
- Productivity
website: https://www.pocketarchive.io/
---
