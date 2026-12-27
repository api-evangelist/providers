---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: true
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server for searching live jobs on European employers' career sites, reading how a company recruits and French salary benchmarks without an account, and, after OAuth sign-
  name: postule.io MCP Server
  slug: postule-io-mcp-server
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/postule-io/plans/postule-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/postule-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/postule-io/conventions/postule-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/postule-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/postule-io/authentication/postule-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/postule-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/postule-io/scopes/postule-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/postule-io-scopes.yml
- group: agent
  href: https://artifacts.apis.io/postule-io/llms/postule-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/postule-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/postule-io/mcp/postule-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/postule-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/postule-io/well-known/postule-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/postule-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/postule-io/hosts/postule-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/postule-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/postule-io/integrations/postule-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/postule-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/postule-io/vendors/postule-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/postule-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/postule-io/security/postule-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/postule-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://postule.io/
- group: docs
  title: ''
  type: Documentation
  url: https://postule.io/ressources
- group: start
  title: ''
  type: Login
  url: https://postule.io/login
- group: commercial
  title: ''
  type: Pricing
  url: https://postule.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://postule.io/legal/privacy
- group: start
  title: ''
  type: SignUp
  url: https://postule.io/register
- group: operate
  title: ''
  type: Support
  url: https://postule.io/en/help/first-applications
- group: commercial
  title: ''
  type: TermsOfService
  url: https://postule.io/legal/cgu
- group: agent
  title: ''
  type: LLMsTxt
  url: https://postule.io/llms.txt
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://postule.io/legal/privacy
created: '2026-12-25'
description: postule.io is a French job-search and automatic job-application service for executives, engineers and tech profiles in France and French-speaking Europe (Switzerland, Luxembourg, Belgium). It searches live jobs on employers' own career sites, tailors CVs and cover letters, fills application forms on ATS platforms such as Workday, SAP SuccessFactors, Greenhouse and Lever, and publishes salary statistics. Developers and AI assistants reach it through a remote MCP server (Streamable HTTP with OAuth 2.1) usable from Claude, ChatGPT and Cursor.
image: https://postule.io/og-fr.png
layout: provider
mcp_servers:
- description: Remote MCP server at postule.io over streamable HTTP requiring OAuth; 7 tools listed.
  name: postule.io MCP server
  slug: postule-io
modified: '2026-12-25'
name: postule.io
nav: Providers
network: true
overview: 'postule.io is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Job, Recruiting, Job Search, and Careers.


  postule.io''s developer surface includes authentication, documentation, pricing, signup flow, support, and 16 more developer resources.'
plans:
- name: postule.io Plans Pricing
  plan_count: 5
  slug: postule-io-plans-pricing
random_paper: 1
scopes:
- name: postule.io Scopes
  scope_count: 2
  slug: postule-io-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 26.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 15.1
      score: 28.1
      weight: 0.15
    base: 24.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.91
  coverage:
    artifact_dirs: 12
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: postule.io Authentication
  slug: postule-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: postule.io Domain Security
  slug: postule-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: postule-io
tags:
- Company
- Job
- Recruiting
- Job Search
- Careers
- Salaries
- MCP
- France
website: https://postule.io/
---
