---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 50.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: WAJ Agentic Access
  operation_count: 7
  slug: waj-ai-agentic-access
  summary_line: 7 operations · 1 acting
api_count: 1
apis:
- description: 'Remote MCP connector for WAJ businesses: bookings and schedules, clients, services, packages and memberships, staff, leads, marketing workflows, inventory and reports, acting with the signed-in user''s'
  name: WAJ MCP Server
  slug: waj-mcp-server
- description: Unauthenticated remote MCP server that finds salons, spas, barbers and clinics on WAJ, lists their services, prices, professionals and open times, and returns a link to book. A per-business variant is
  name: WAJ Booking MCP Server
  slug: waj-booking-mcp-server
- baseURL: https://waj.ai
  baseurl_source: declared
  description: The A2a API from WAJ, for a2a.
  name: WAJ A2a API
  slug: waj-ai-a2a-api
- baseURL: https://waj.ai
  baseurl_source: declared
  description: The Blog API from WAJ, for blog.
  name: WAJ Blog API
  slug: waj-ai-blog-api
- baseURL: https://waj.ai
  baseurl_source: declared
  description: The Blog Markdown API from WAJ, for blog markdown.
  name: WAJ Blog Markdown API
  slug: waj-ai-blog-markdown-api
- baseURL: https://waj.ai
  baseurl_source: declared
  description: The Blog Search API from WAJ, for blog search.
  name: WAJ Blog Search API
  slug: waj-ai-blog-search-api
- baseURL: https://waj.ai
  baseurl_source: declared
  description: The Docs Markdown API from WAJ, for docs markdown.
  name: WAJ Docs Markdown API
  slug: waj-ai-docs-markdown-api
- baseURL: https://waj.ai
  baseurl_source: declared
  description: The Docs Search API from WAJ, for docs search.
  name: WAJ Docs Search API
  slug: waj-ai-docs-search-api
- baseURL: https://waj.ai
  baseurl_source: declared
  description: The Docs Sidebar API from WAJ, for docs sidebar.
  name: WAJ Docs Sidebar API
  slug: waj-ai-docs-sidebar-api
artifact_total: 24
common:
- group: agent
  href: https://artifacts.apis.io/waj-ai/agentic-access/waj-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/waj-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/waj-ai/plans/waj-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/waj-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/waj-ai/rules/waj-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/waj-ai-rules.yml
- group: agent
  href: https://artifacts.apis.io/waj-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/waj-ai/conventions/waj-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/waj-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/waj-ai/authentication/waj-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/waj-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/waj-ai/scopes/waj-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/waj-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/waj-ai/errors/waj-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/waj-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/waj-ai/conformance/waj-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/waj-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/waj-ai/overlays/waj-ai-content-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/waj-ai-content-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/waj-ai/llms/waj-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/waj-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/waj-ai/a2a/waj-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/waj-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/waj-ai/mcp/waj-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/waj-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/waj-ai/well-known/waj-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/waj-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/waj-ai/hosts/waj-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/waj-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/waj-ai/integrations/waj-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/waj-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/waj-ai/vendors/waj-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/waj-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/waj-ai/security/waj-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/waj-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://waj.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://waj.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://waj.ai/docs/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://waj.ai/pricing
- group: operate
  title: ''
  type: Support
  url: https://waj.ai/support
- group: company
  title: ''
  type: Blog
  url: https://waj.ai/blogs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://waj.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://waj.ai/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/waj-1
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://waj.ai/privacy-policy
created: '2026-12-24'
description: 'WAJ (Arabic: وج) is an Arabic-first, AI-powered management platform for salons, spas, barbershops, aesthetic and medical clinics across the Middle East and North Africa, covering online booking, calendar, POS and checkout, payments, staff and payroll, inventory, memberships, WhatsApp automation and reports. Founded in 2023 with offices in Dubai and Amman, it publishes a read-only public content API for its documentation and blog, an A2A site-assistant agent, an unauthenticated WAJ Booking MCP server for finding businesses and open times, and an OAuth-protected WAJ MCP connector that lets Claude, ChatGPT and other AI apps work with a business''s own bookings, clients, staff and reports. The record was first harvested from the MCP registry entry "WAJ Booking" (ai.waj/booking).'
image: https://waj.ai/assets/logos/logo.svg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.waj.ai requiring OAuth; 6 tools listed.
  name: WAJ MCP servers
  slug: waj-mcp-servers
modified: '2026-12-24'
name: WAJ
nav: Providers
network: true
overview: 'WAJ publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including A2a API, Blog API, Blog Markdown API, and 6 more. Tagged areas include Company, Salon, Booking, Point-of-Sale, and Business Management.


  The WAJ catalog on APIs.io includes 1 Spectral governance ruleset.


  WAJ''s developer surface includes authentication, documentation, getting-started guide, pricing, support, engineering blog, and 22 more developer resources.'
plans:
- name: WAJ Plans Pricing
  plan_count: 5
  slug: waj-ai-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: WAJ Rate Limits
  slug: waj-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: WAJ API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: waj-ai-rules
scopes:
- name: WAJ Scopes
  scope_count: 5
  slug: waj-ai-scopes
  summary_line: 5 scopes
score:
  band: developing
  composite: 44.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.14
      facet: regulatory
      mean: 12.1
      score: 26.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.59
  coverage:
    artifact_dirs: 22
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 49.3
    developer_ergonomics: 46.5
    discoverability: 85.0
    operational_transparency: 4.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 26.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: WAJ Authentication
  slug: waj-ai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: WAJ Domain Security
  slug: waj-ai-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 7
skills:
- name: business-trends
  slug: waj-ai-business-trends
  url: https://artifacts.apis.io/waj-ai/skills/waj-ai-business-trends.md
- name: client-retention
  slug: waj-ai-client-retention
  url: https://artifacts.apis.io/waj-ai/skills/waj-ai-client-retention.md
- name: daily-briefing
  slug: waj-ai-daily-briefing
  url: https://artifacts.apis.io/waj-ai/skills/waj-ai-daily-briefing.md
- name: sales-analysis
  slug: waj-ai-sales-analysis
  url: https://artifacts.apis.io/waj-ai/skills/waj-ai-sales-analysis.md
- name: search-waj-docs
  slug: waj-ai-search-waj-docs
  url: https://artifacts.apis.io/waj-ai/skills/waj-ai-search-waj-docs.md
- name: staff-performance
  slug: waj-ai-staff-performance
  url: https://artifacts.apis.io/waj-ai/skills/waj-ai-staff-performance.md
- name: stock-check
  slug: waj-ai-stock-check
  url: https://artifacts.apis.io/waj-ai/skills/waj-ai-stock-check.md
slug: waj-ai
tags:
- Company
- Salon
- Booking
- Point-of-Sale
- Business Management
- MCP
- A2A
- Healthcare
- Middle East
website: https://waj.ai/
---
