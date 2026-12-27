---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Corvera''s hosted Model Context Protocol server. A single OAuth-secured HTTP MCP endpoint that exposes governed CPG datasets — retailer, distributor, logistics, ERP, warehouse, and ecommerce data — as '
  name: Corvera MCP Server
  slug: corvera-mcp-server
artifact_total: 8
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.corvera.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.corvera.ai
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.corvera.ai/quickstart
- group: agent
  href: https://artifacts.apis.io/corvera/mcp/corvera-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/corvera-mcp.yml
- group: auth
  href: https://artifacts.apis.io/corvera/authentication/corvera-authentication.yml
  title: ''
  type: Authentication
  url: authentication/corvera-authentication.yml
- group: auth
  href: https://artifacts.apis.io/corvera/scopes/corvera-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/corvera-scopes.yml
- group: agent
  href: https://artifacts.apis.io/corvera/well-known/corvera-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/corvera-well-known.yml
- group: agent
  href: https://artifacts.apis.io/corvera/llms/corvera-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/corvera-llms.txt
- group: operate
  href: https://artifacts.apis.io/corvera/changelog/corvera-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/corvera-changelog.yml
- group: design
  href: https://artifacts.apis.io/corvera/conventions/corvera-conventions.yml
  title: ''
  type: Conventions
  url: conventions/corvera-conventions.yml
- group: design
  href: https://artifacts.apis.io/corvera/conformance/corvera-conformance.yml
  title: ''
  type: Conformance
  url: conformance/corvera-conformance.yml
- group: auth
  href: https://artifacts.apis.io/corvera/security/corvera-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/corvera-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/corvera/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Blog
  url: https://corvera.ai/blog
- group: operate
  title: ''
  type: HelpCenter
  url: https://corvera.ai/faq
- group: start
  title: ''
  type: SignUp
  url: https://corvera.ai/schedule-demo
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://corvera.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://corvera.ai/terms-conditions
- group: company
  title: ''
  type: Website
  url: https://corvera.ai/
- group: commercial
  href: https://artifacts.apis.io/corvera/terms/corvera-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/corvera-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/corvera/privacy/corvera-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/corvera-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/corvera/data-license/corvera-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/corvera-data-license.yml
created: '2026-07-17'
description: Corvera is an AI-native context layer for consumer packaged goods (CPG) brands, backed by Y Combinator (Winter 2026). It unifies data from retailers, distributors, logistics providers, ERP systems, data warehouses, and ecommerce platforms into a single governed source of truth that AI tools can query directly over the Model Context Protocol (MCP). Rather than shipping a traditional REST API or SDKs, Corvera exposes a hosted, OAuth-secured MCP server at https://mcp.corvera.ai/mcp that any MCP-capable tool (Claude, ChatGPT, Cursor, Lovable, Replit) can connect to; the tools an account can call are gated by the integrations it has connected. Capabilities span category management, pricing and promotion ROI, demand forecasting, inventory management, cashflow tracking, and marketing-mix ROI, with role-based dataset access controls, a shared business glossary (Context), canonical entity mappings, and an admin activity feed. The platform normalizes cross-retailer sales calendars, resolves
  product mappings across sources, and makes governed datasets legible to AI-native CPG teams without dedicated data engineers.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/corvera.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.corvera.ai over HTTP; 27 tools listed.
  name: Corvera MCP Server
  slug: corvera
modified: '2026-07-18'
name: Corvera
nav: Providers
network: true
overview: 'Corvera is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, Consumer Packaged Goods, Retail, and Data.


  Corvera''s developer surface includes documentation, getting-started guide, authentication, changelog, engineering blog, signup flow, and 16 more developer resources.'
random_paper: 34
scopes:
- name: Corvera Scopes
  scope_count: 4
  slug: corvera-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 25.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 23.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.36
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 20.3
    discoverability: 75.0
    operational_transparency: 14.3
  previous_composite: 25.4
  provenance:
    conformance: first-party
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
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/corvera/corvera-2026-07-25T210449.png
security:
- kind: authentication
  name: Corvera Authentication
  slug: corvera-authentication
  summary_line: oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: Corvera Domain Security
  slug: corvera-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Connect Corvera and explore available data
  slug: corvera-connect-and-explore
  url: https://artifacts.apis.io/corvera/skills/corvera-connect-and-explore.md
- name: Compare cross-retailer sales week-for-week
  slug: corvera-cross-retailer-sales
  url: https://artifacts.apis.io/corvera/skills/corvera-cross-retailer-sales.md
- name: Track distributor depletions and velocity
  slug: corvera-distributor-depletions
  url: https://artifacts.apis.io/corvera/skills/corvera-distributor-depletions.md
slug: corvera
tags:
- Company
- MCP
- Consumer Packaged Goods
- Retail
- Data
- Context Layer
- AI Agents
- Analytics
- Y Combinator
website: https://corvera.ai/
---
