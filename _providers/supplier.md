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
    agent_skills: verified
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
    mcp_server: platform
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
  score: 23.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://supplier.io/feed
- group: company
  title: ''
  type: Website
  url: https://supplier.io
- group: company
  title: ''
  type: About
  url: https://supplier.io/about
- group: company
  title: ''
  type: Blog
  url: https://supplier.io/blog-index
- group: commercial
  title: ''
  type: Pricing
  url: https://supplier.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://supplierio.zendesk.com/
- group: start
  title: ''
  type: Login
  url: https://explorer.supplier.io/Login/sign_in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://supplier.io/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://supplier.io/privacy-policy
- group: agent
  href: https://artifacts.apis.io/supplier/mcp/supplier-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/supplier-mcp.yml
- group: agent
  href: https://artifacts.apis.io/supplier/well-known/supplier-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/supplier-well-known.yml
- group: agent
  href: https://artifacts.apis.io/supplier/llms/supplier-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/supplier-llms.txt
- group: auth
  href: https://artifacts.apis.io/supplier/authentication/supplier-authentication.yml
  title: ''
  type: Authentication
  url: authentication/supplier-authentication.yml
- group: auth
  href: https://artifacts.apis.io/supplier/scopes/supplier-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/supplier-scopes.yml
- group: design
  href: https://artifacts.apis.io/supplier/conformance/supplier-conformance.yml
  title: ''
  type: Conformance
  url: conformance/supplier-conformance.yml
- group: auth
  href: https://artifacts.apis.io/supplier/security/supplier-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/supplier-domain-security.yml
- group: other
  href: https://artifacts.apis.io/supplier/privacy/supplier-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/supplier-privacy-policy.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://supplier.io/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://supplier.io/.well-known/skills/index.json
created: '2026-07-17'
description: Supplier.io is a supplier intelligence and supplier diversity platform for enterprise procurement teams. It pairs a database of 20M+ suppliers enriched from 450+ sources with spend analytics, diverse- and small-business spend reporting, Tier 2 reporting, supplier discovery and sourcing (Supplier Explorer), economic impact analysis, and Scope 3 carbon/ESG analytics. Backed by Norwest Venture Partners, it serves Fortune 100 procurement organizations. Its only public machine-accessible surface is a published Model Context Protocol (MCP) server (the Royal MCP WordPress plugin) at supplier.io; there is no documented public developer REST API.
image: https://supplier.io/wp-content/uploads/2025/07/SupplierIO-OG.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at supplier.io over HTTP.
  name: Supplier MCP Server
  slug: supplier
modified: '2026-10-06'
name: Supplier
nav: Providers
network: true
overview: 'Supplier is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Procurement, Supply Chain, Supplier Diversity, and Spend Analytics.


  Supplier''s developer surface includes engineering blog, pricing, support, authentication, and 15 more developer resources.'
random_paper: 4
scopes:
- name: Supplier Scopes
  scope_count: 1
  slug: supplier-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: emerging
  composite: 23.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    base: 21.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.34
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 24.9
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 23.3
  provenance:
    conformance: first-party
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/supplier/supplier-2026-09-02T161304.png
security:
- kind: authentication
  name: Supplier Authentication
  slug: supplier-authentication
  summary_line: oauth2/apiKey/http · 3 schemes
- kind: domain-security
  name: Supplier Domain Security
  slug: supplier-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: supplier
tags:
- Company
- Procurement
- Supply Chain
- Supplier Diversity
- Spend Analytics
- Sourcing
- ESG
- Sustainability
- MCP
website: https://supplier.io
---
