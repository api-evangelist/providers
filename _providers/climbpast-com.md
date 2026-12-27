---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote HTTP Model Context Protocol server that exposes Google Analytics 4, Google Search Console and Google Tag Manager as 29 MCP tools (whoami, list_properties, get_ga4_report, get_gsc_performance, i
  name: ClimbPast MCP Server
  slug: climbpast-mcp-server
artifact_total: 7
common:
- group: build
  href: https://artifacts.apis.io/climbpast-com/integrations/climbpast-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/climbpast-com-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/climbpast-com/plans/climbpast-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/climbpast-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/climbpast-com/conventions/climbpast-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/climbpast-com-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://climbpast.com/security
- group: auth
  href: https://artifacts.apis.io/climbpast-com/authentication/climbpast-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/climbpast-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/climbpast-com/conformance/climbpast-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/climbpast-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/climbpast-com/llms/climbpast-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/climbpast-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/climbpast-com/mcp/climbpast-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/climbpast-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/climbpast-com/hosts/climbpast-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/climbpast-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/climbpast-com/vendors/climbpast-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/climbpast-com-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://climbpast.com/guides/getting-started-with-ga4
- group: auth
  href: https://artifacts.apis.io/climbpast-com/security/climbpast-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/climbpast-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/climbpast-com/security/climbpast-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/climbpast-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://climbpast.com/
- group: docs
  title: ''
  type: Documentation
  url: https://climbpast.com/docs/mcp
- group: docs
  title: ''
  type: Guides
  url: https://climbpast.com/guides
- group: company
  title: ''
  type: Blog
  url: https://climbpast.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://climbpast.com/pricing
- group: auth
  title: ''
  type: Security
  url: https://climbpast.com/security
- group: start
  title: ''
  type: SignUp
  url: https://climbpast.com/signup
- group: start
  title: ''
  type: Login
  url: https://climbpast.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://climbpast.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://climbpast.com/privacy
- group: agent
  title: ''
  type: LlmsTxt
  url: https://climbpast.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/climbpast-com/terms/climbpast-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/climbpast-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/climbpast-com/privacy/climbpast-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/climbpast-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/climbpast-com/eligibility/climbpast-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/climbpast-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/climbpast-com/ai-preferences/climbpast-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/climbpast-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/climbpast-com/data-license/climbpast-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/climbpast-com-data-license.yml
created: '2026-11-04'
description: ClimbPast is a hosted Model Context Protocol (MCP) server that gives AI agents such as Claude, Claude Code, ChatGPT and Cursor read and edit access to Google Analytics 4, Google Search Console and Google Tag Manager through a single revocable cp_ API key (Bearer token). It exposes 29 MCP tools covering GA4 reports and realtime data, Search Console performance, URL inspection and sitemaps, and Tag Manager containers. Users connect Google through verified OAuth. Access is read-only by default, and write access is a separate opt-in. Pricing is a 3-day free trial, then $10 per month.
image: https://climbpast.com/opengraph-image?v=2
layout: provider
mcp_servers:
- description: 'Official hosted remote HTTP MCP server from ClimbPast exposing Google Analytics 4, Google Search Console and Google Tag Manager as 29 tools. Tool names and parameters are as PUBLISHED in the provider '
  name: ClimbPast MCP Server
  slug: climbpast-mcp-server
modified: '2026-11-04'
name: ClimbPast
nav: Providers
network: true
overview: 'ClimbPast is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, Google Analytics, Search Console, and Google Tag Manager.


  ClimbPast''s developer surface includes authentication, getting-started guide, documentation, engineering blog, pricing, signup flow, and 23 more developer resources.'
plans:
- name: ClimbPast Plans Pricing
  plan_count: 1
  slug: climbpast-com-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: ClimbPast Rate Limits
  slug: climbpast-com-rate-limits
score:
  band: thin
  composite: 36.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.07
      facet: regulatory
      mean: 15.1
      score: 28.9
      weight: 0.15
    base: 34.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.15
  coverage:
    artifact_dirs: 21
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.1
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ClimbPast Authentication
  slug: climbpast-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ClimbPast Domain Security
  slug: climbpast-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: trust-center
  name: ClimbPast Trust Center
  slug: climbpast-com-trust-center
  summary_line: SOC 2
slug: climbpast-com
tags:
- Company
- MCP
- Google Analytics
- Search Console
- Google Tag Manager
- Analytics
- SEO
- AI Agents
website: https://climbpast.com/
---
