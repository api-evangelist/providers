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
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 63.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 1
  name: Tunc Doc Agentic Access
  operation_count: 14
  slug: tuncdoc-com-agentic-access
  summary_line: 14 operations · 8 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Remote MCP server where agents create, read and edit docs, sheets and decks; sign in with Tunc OAuth or send a Tunc API key as a Bearer token.
  name: Tunc Doc MCP Server
  slug: tunc-doc-mcp
- description: A2A 1.0 JSON-RPC agent exposing the Tunc Doc tools as skills, described by the agent card at tuncdoc.com/.well-known/agent-card.json.
  name: Tunc Doc A2A Agent
  slug: tunc-doc-a2a
- baseURL: https://api.tuncdoc.com
  baseurl_source: declared
  description: The Docs API from Tunc Doc, for docs.
  name: Tunc Doc Docs API
  slug: tuncdoc-com-docs-api
- baseURL: https://api.tuncdoc.com
  baseurl_source: declared
  description: The Storage API from Tunc Doc, for storage.
  name: Tunc Doc Storage API
  slug: tuncdoc-com-storage-api
- baseURL: https://api.tuncdoc.com
  baseurl_source: declared
  description: The Tool API from Tunc Doc, for tool.
  name: Tunc Doc Tool API
  slug: tuncdoc-com-tool-api
artifact_total: 16
common:
- group: build
  href: https://artifacts.apis.io/tuncdoc-com/integrations/tuncdoc-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/tuncdoc-com-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/tuncdoc-com/agentic-access/tuncdoc-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tuncdoc-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/tuncdoc-com/rate-limits/tuncdoc-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tuncdoc-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tuncdoc-com/plans/tuncdoc-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tuncdoc-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tuncdoc-com/rules/tuncdoc-com-rules.yml
  title: ''
  type: Spectral
  url: rules/tuncdoc-com-rules.yml
- group: design
  href: https://artifacts.apis.io/tuncdoc-com/vocabulary/tuncdoc-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tuncdoc-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tuncdoc-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tuncdoc-com/conventions/tuncdoc-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tuncdoc-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/tuncdoc-com/lifecycle/tuncdoc-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tuncdoc-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tuncdoc-com/errors/tuncdoc-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tuncdoc-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tuncdoc-com/conformance/tuncdoc-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tuncdoc-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tuncdoc-com/llms/tuncdoc-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tuncdoc-com-llms.txt
- group: other
  href: https://artifacts.apis.io/tuncdoc-com/a2a/tuncdoc-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/tuncdoc-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/tuncdoc-com/mcp/tuncdoc-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/tuncdoc-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/tuncdoc-com/mcp/tuncdoc-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tuncdoc-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tuncdoc-com/well-known/tuncdoc-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tuncdoc-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/tuncdoc-com/hosts/tuncdoc-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tuncdoc-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tuncdoc-com/vendors/tuncdoc-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tuncdoc-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/tuncdoc-com/packages/tuncdoc-com-packages.yml
  title: ''
  type: SDKs
  url: packages/tuncdoc-com-packages.yml
- group: build
  href: https://artifacts.apis.io/tuncdoc-com/packages/tuncdoc-com-packages.yml
  title: ''
  type: Packages
  url: packages/tuncdoc-com-packages.yml
- group: company
  title: ''
  type: Website
  url: https://tuncdoc.com/
- group: auth
  href: https://artifacts.apis.io/tuncdoc-com/scopes/tuncdoc-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/tuncdoc-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/tuncdoc-com/authentication/tuncdoc-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tuncdoc-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tuncdoc-com/security/tuncdoc-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tuncdoc-com-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://tuncdoc.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://tuncdoc.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tuncdoc.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tuncdoc.com/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://tuncdoc.com/examples
- group: company
  title: ''
  type: Blog
  url: https://tunc.ai/blog
- group: start
  title: ''
  type: SignUp
  url: https://tunchub.com/login
created: '2026-12-24'
description: Tunc Doc, made by TUNC.AI (TUNC LLC), is where AI agents write documents, spreadsheets and slide decks. Agents create, read and edit docs, sheets and decks over a remote MCP server, an A2A 1.0 agent or a REST API, import and export Word (DOCX), Excel (XLSX) and PowerPoint (PPTX) files, and every file gets a short private link that people open after signing in with their Tunc account. Access uses Tunc API keys or OAuth 2.1 via Tunc Core.
image: https://tuncdoc.com/social/tunc-doc-v2.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.tuncdoc.com requiring OAuth; 23 tools listed.
  name: Tunc Doc MCP server
  slug: tunc-doc-mcp-server
modified: '2026-12-24'
name: Tunc Doc
nav: Providers
network: true
overview: 'Tunc Doc publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Docs API, Storage API, Tool API, and 2 more. Tagged areas include Company, Documents, Spreadsheets, Presentations, and AI Agents.


  The Tunc Doc catalog on APIs.io includes 1 Spectral governance ruleset.


  Tunc Doc''s developer surface includes authentication, documentation, pricing, getting-started guide, engineering blog, signup flow, and 25 more developer resources.'
plans:
- name: Tunc Doc Plans Pricing
  plan_count: 2
  slug: tuncdoc-com-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 3
  name: Tunc Doc Rate Limits
  slug: tuncdoc-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Tunc Doc API Rules
  rule_count: 45
  severity_counts:
    error: 41
    hint: 0
    info: 2
    warn: 2
  slug: tuncdoc-com-rules
scopes:
- name: Tunc Doc Scopes
  scope_count: 3
  slug: tuncdoc-com-scopes
  summary_line: 3 scopes · authorizationCode/deviceAuthorization
score:
  band: developing
  composite: 50.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.61
  coverage:
    artifact_dirs: 24
    catalog_earned: 62.8
    catalog_earned_first_party: 20.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 60.0
    developer_ergonomics: 43.6
    discoverability: 85.0
    operational_transparency: 28.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Tunc Doc Authentication
  slug: tuncdoc-com-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Tunc Doc Domain Security
  slug: tuncdoc-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
skill_count: 3
skills:
- name: tuncdoc-com-call-tool-by-name
  slug: tuncdoc-com-call-tool-by-name
  url: https://artifacts.apis.io/tuncdoc-com/skills/tuncdoc-com-call-tool-by-name.md
- name: tuncdoc-com-import-office-file
  slug: tuncdoc-com-import-office-file
  url: https://artifacts.apis.io/tuncdoc-com/skills/tuncdoc-com-import-office-file.md
- name: tuncdoc-com-write-and-export-document
  slug: tuncdoc-com-write-and-export-document
  url: https://artifacts.apis.io/tuncdoc-com/skills/tuncdoc-com-write-and-export-document.md
slug: tuncdoc-com
tags:
- Company
- Documents
- Spreadsheets
- Presentations
- AI Agents
- MCP
- A2A
- Office Formats
website: https://tuncdoc.com/
---
