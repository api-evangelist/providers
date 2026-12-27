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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 11.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hosted Model Context Protocol server (streamable HTTP, no authentication) that answers questions about Canadian official statistics. It exposes plan_query, search_tools and call_tool; call_tool runs a
  name: MapleStats MCP Server
  slug: maplestats-mcp
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/danielstats-io/rate-limits/danielstats-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/danielstats-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/danielstats-io/plans/danielstats-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/danielstats-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/danielstats-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/danielstats-io/changelog/danielstats-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/danielstats-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/danielstats-io/conventions/danielstats-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/danielstats-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/dsanchezp18/maplestats-mcp/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/danielstats-io/security/danielstats-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/danielstats-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/danielstats-io/authentication/danielstats-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/danielstats-io-authentication.yml
- group: operate
  href: https://artifacts.apis.io/danielstats-io/lifecycle/danielstats-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/danielstats-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/danielstats-io/lifecycle/danielstats-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/danielstats-io-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/danielstats-io/llms/danielstats-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/danielstats-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/danielstats-io/mcp/danielstats-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/danielstats-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/danielstats-io/hosts/danielstats-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/danielstats-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/danielstats-io/integrations/danielstats-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/danielstats-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/danielstats-io/vendors/danielstats-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/danielstats-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/danielstats-io/packages/danielstats-io-packages.yml
  title: ''
  type: SDKs
  url: packages/danielstats-io-packages.yml
- group: build
  href: https://artifacts.apis.io/danielstats-io/packages/danielstats-io-packages.yml
  title: ''
  type: Packages
  url: packages/danielstats-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/danielstats-io/security/danielstats-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/danielstats-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://maplestats.danielstats.io/
- group: docs
  title: ''
  type: Documentation
  url: https://maplestats.danielstats.io/connect.html
- group: docs
  title: ''
  type: APIReference
  url: https://maplestats.danielstats.io/tools.html
- group: start
  title: ''
  type: GettingStarted
  url: https://maplestats.danielstats.io/connect.html
- group: operate
  title: ''
  type: Support
  url: https://github.com/dsanchezp18/maplestats-mcp/issues
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dsanchezp18
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/dsanchezp18/maplestats-mcp
- group: operate
  title: ''
  type: Roadmap
  url: https://github.com/dsanchezp18/maplestats-mcp/blob/main/docs/ROADMAP.md
- group: commercial
  title: ''
  type: TermsOfService
  url: https://maplestats.danielstats.io/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://maplestats.danielstats.io/privacy.html
- group: company
  title: ''
  type: Blog
  url: https://danielstats.io/posts-english.html
- group: operate
  title: ''
  type: FAQ
  url: https://maplestats.danielstats.io/faq.html
- group: other
  title: ''
  type: DataResidency
  url: https://maplestats.danielstats.io/privacy.html
created: '2026-12-24'
description: MapleStats MCP is an open-source (MIT) Model Context Protocol server for Canadian open data, built and run by economist Daniel Sánchez Pazmiño. It gives AI agents cited, checkable official figures from Statistics Canada, the Bank of Canada, CMHC, federal agencies, the federal open-data portal and provincial, territorial and city catalogues, in English and French. Agents see three tools (plan_query, search_tools, call_tool) and reach the rest through search. It runs as a free hosted streamable-HTTP endpoint with no account or API key, or locally over stdio with uvx maplestats-mcp, and ships thin R, Python, Julia and Stata clients.
image: https://danielstats.io/assets/images/icon-social.jpeg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.maplestats.danielstats.io; 3 tools listed.
  name: MapleStats MCP
  slug: maplestats-mcp
modified: '2026-12-24'
name: MapleStats MCP
nav: Providers
network: true
overview: 'MapleStats MCP is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, Open Data, Statistics, and Canada.


  MapleStats MCP''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 24 more developer resources.'
plans:
- name: MapleStats MCP Plans Pricing
  plan_count: 1
  slug: danielstats-io-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 2
  name: MapleStats MCP Rate Limits
  slug: danielstats-io-rate-limits
score:
  band: thin
  composite: 36.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.34
      facet: regulatory
      mean: 13.3
      score: 28.9
      weight: 0.15
    base: 34.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.48
  coverage:
    artifact_dirs: 16
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 60.5
    discoverability: 75.0
    operational_transparency: 59.5
  provenance:
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 28.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: MapleStats MCP Authentication
  slug: danielstats-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: MapleStats MCP Domain Security
  slug: danielstats-io-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: MapleStats MCP Vulnerability Disclosure
  slug: danielstats-io-vulnerability-disclosure
  summary_line: contact published
skill_count: 1
skills:
- name: maplestats
  slug: danielstats-io-maplestats
  url: https://artifacts.apis.io/danielstats-io/skills/danielstats-io-maplestats.md
slug: danielstats-io
tags:
- Company
- MCP
- Open Data
- Statistics
- Canada
- Government Data
- Economics
- AI Agents
website: https://maplestats.danielstats.io/
---
