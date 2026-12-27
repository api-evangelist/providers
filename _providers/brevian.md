---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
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
  score: 26.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Brevian's hosted (remote) Model Context Protocol server, exposing revenue-execution context (knowledge, deals, conversations, pipeline) to MCP-capable agents. Access is gated by OAuth 2.1 (authorizati
  name: Brevian MCP Server
  slug: brevian-mcp-server
artifact_total: 6
common:
- group: company
  title: ''
  type: Website
  url: https://brevian.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.brevian.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.brevian.ai/
- group: operate
  title: ''
  type: Support
  url: https://docs.brevian.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.brevian.ai/resources
- group: start
  title: ''
  type: SignUp
  url: https://app.brevian.ai/
- group: start
  title: ''
  type: Login
  url: https://app.brevian.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.brevian.ai/security/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.brevian.ai/security/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/brevian-ai
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.brevian.ai/release_notes/all_release_notes
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.brevian.ai/
- group: agent
  href: https://artifacts.apis.io/brevian/mcp/brevian-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/brevian-mcp.yml
- group: agent
  href: https://artifacts.apis.io/brevian/well-known/brevian-well-known.yml
  title: OAuth Authorization Server / OpenID discovery
  type: WellKnown
  url: well-known/brevian-well-known.yml
- group: auth
  href: https://artifacts.apis.io/brevian/authentication/brevian-authentication.yml
  title: ''
  type: Authentication
  url: authentication/brevian-authentication.yml
- group: auth
  href: https://artifacts.apis.io/brevian/scopes/brevian-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/brevian-scopes.yml
- group: design
  href: https://artifacts.apis.io/brevian/conventions/brevian-conventions.yml
  title: ''
  type: Conventions
  url: conventions/brevian-conventions.yml
- group: operate
  href: https://artifacts.apis.io/brevian/changelog/brevian-changelog.yml
  title: Product Pulse (structured)
  type: ChangeLog
  url: changelog/brevian-changelog.yml
- group: agent
  href: https://artifacts.apis.io/brevian/llms/brevian-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/brevian-llms.txt
- group: auth
  href: https://artifacts.apis.io/brevian/security/brevian-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brevian-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/brevian/terms/brevian-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/brevian-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/brevian/privacy/brevian-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/brevian-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/brevian/eligibility/brevian-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/brevian-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/brevian/ai-preferences/brevian-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/brevian-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/brevian/data-license/brevian-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/brevian-data-license.yml
created: '2026-07-17'
description: Brevian is a Revenue Execution AI platform for enterprise sales teams. It operates across the full deal lifecycle — preparing reps before calls, guiding them in real time during conversations, automatically capturing deal context into the CRM, and detecting patterns across deals. Brevian connects product knowledge, deals, conversations, and pipeline into a single knowledge graph that sits on top of an existing stack (Salesforce or HubSpot for CRM, Gong or Chorus for conversation intelligence, Zoom, Google Meet, or Microsoft Teams for calls). It exposes a hosted Model Context Protocol (MCP) server so agents can access that revenue-execution context under OAuth. Founded by Vinay Wagh (CEO, ex-Databricks) and Anupreet Walia (CTO); backed by Felicis.
image: https://cdn.prod.website-files.com/68ae7d3f5a3cc059a9f4e2bb/695d011141b1c3f8e8de87eb_opengraph.png
layout: provider
mcp_servers:
- description: Brevian's hosted (remote) Model Context Protocol server for its Revenue Execution AI platform. Exposes Brevian knowledge, deals, and pipeline context to MCP-capable agents. Access is gated by OAuth 2.
  name: Brevian MCP Server
  slug: brevian
modified: '2026-07-18'
name: Brevian
nav: Providers
network: true
overview: 'Brevian is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Sales, Revenue Execution, and AI Agents.


  Brevian''s developer surface includes documentation, support, engineering blog, signup flow, changelog, authentication, and 19 more developer resources.'
random_paper: 23
scopes:
- name: Brevian Scopes
  scope_count: 1
  slug: brevian-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: emerging
  composite: 26.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 15.1
      score: 23.8
      weight: 0.15
    base: 24.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.16
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 37.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 75.0
    operational_transparency: 19.0
  previous_composite: 26.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/brevian/brevian-2026-07-25T203755.png
security:
- kind: authentication
  name: Brevian Authentication
  slug: brevian-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Brevian Domain Security
  slug: brevian-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Brevian Trust Center
  slug: brevian-trust-center
  summary_line: trust center published
slug: brevian
tags:
- Company
- Artificial Intelligence
- Sales
- Revenue Execution
- AI Agents
- CRM
- MCP
- Enterprise
website: https://brevian.ai
---
