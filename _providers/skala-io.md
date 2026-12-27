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
    mcp_registry_listing: hosted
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
  score: 31.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server that connects AI assistants (Claude, ChatGPT, Cursor, Codex, VS Code) to Skala to access global incorporation, browse document templates, track deadlines, search c
  name: Skala MCP Server
  slug: skala-mcp
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/skala-io/plans/skala-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/skala-io-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/skala-io/authentication/skala-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/skala-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/skala-io/scopes/skala-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/skala-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/skala-io/conformance/skala-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/skala-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/skala-io/llms/skala-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skala-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/skala-io/mcp/skala-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/skala-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/skala-io/well-known/skala-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/skala-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/skala-io/hosts/skala-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/skala-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/skala-io/integrations/skala-io-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/skala-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/skala-io/vendors/skala-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/skala-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/skala-io/packages/skala-io-packages.yml
  title: ''
  type: SDKs
  url: packages/skala-io-packages.yml
- group: build
  href: https://artifacts.apis.io/skala-io/packages/skala-io-packages.yml
  title: ''
  type: Packages
  url: packages/skala-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/skala-io/security/skala-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skala-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.skala.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.skala.io/mcp
- group: company
  title: ''
  type: Blog
  url: https://www.skala.io/blog
- group: company
  title: ''
  type: About
  url: https://www.skala.io/about
- group: other
  title: ''
  type: Leadership
  url: https://www.skala.io/team
- group: start
  title: ''
  type: GettingStarted
  url: https://app.skala.io/
- group: start
  title: ''
  type: Login
  url: https://app.skala.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/skala-io
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/skala-io
- group: other
  title: ''
  type: X
  url: https://x.com/Skala_io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.skala.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.skala.io/privacy-policy
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/skala-io/skala-legal-skills
created: '2026-11-25'
description: 'Skala (Skala Inc.) is a legal platform for startups that lets founders register and manage companies in key jurisdictions (US C-Corp, LLC and Public Benefit Corporation, Wyoming, Panama, British Virgin Islands, UAE free zones), protect their brand with trademarks, raise financing with SAFE and loan templates, generate legal documents such as NDAs and contractor or employment agreements, and hire a team. It also offers AI tools: a legal assistant, open-source legal skills on GitHub, and the Skala MCP server at https://ai.skala.io/mcp, which connects AI assistants to incorporation, document templates, deadlines, corporate services and the Skala legal team.'
image: https://cdn.prod.website-files.com/67176c3029f516f2257f62cf/6a3ab8f262c5385e5c053d3e_Main%20(1).webp
layout: provider
mcp_servers:
- description: Official remote MCP server from Skala (Skala Inc.). It connects AI assistants to Skala's incorporation, legal document template, corporate services, deadline and support features. Skala's docs say som
  name: Skala MCP Server
  slug: skala-mcp-server
modified: '2026-11-25'
name: Skala
nav: Providers
network: true
overview: 'Skala is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legal, Incorporation, Startups, and Legal Documents.


  Skala''s developer surface includes authentication, documentation, engineering blog, getting-started guide, and 22 more developer resources.'
plans:
- name: Skala Plans Pricing
  plan_count: 2
  slug: skala-io-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: Skala Rate Limits
  slug: skala-io-rate-limits
scopes:
- name: Skala Scopes
  scope_count: 1
  slug: skala-io-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 31.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    base: 29.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.97
  coverage:
    artifact_dirs: 16
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 48.1
    discoverability: 76.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Skala Authentication
  slug: skala-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Skala Domain Security
  slug: skala-io-domain-security
  summary_line: TLSv1.3 · HSTS
slug: skala-io
tags:
- Company
- Legal
- Incorporation
- Startups
- Legal Documents
- Trademarks
- Fundraising
- MCP
- AI Agents
website: https://www.skala.io/
---
