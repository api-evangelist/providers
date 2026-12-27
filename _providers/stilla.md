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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Programmatic access to Stilla's capabilities. The REST API and the remote MCP server are protected by OAuth 2.0 / OIDC (WorkOS AuthKit). The OpenAPI document is served at api.stilla.ai/openapi.json bu
  name: Stilla API
  slug: stilla-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/stilla/plans/stilla-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stilla-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.stilla.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://stilla.ai/docs
- group: docs
  title: ''
  type: Documentation
  url: https://stilla.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://stilla.ai/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://stilla.ai/docs/support
- group: company
  title: ''
  type: Blog
  url: https://stilla.ai/blog
- group: operate
  href: https://artifacts.apis.io/stilla/changelog/stilla-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/stilla-changelog.yml
- group: operate
  title: Changelog (site)
  type: ChangeLog
  url: https://stilla.ai/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.stilla.ai
- group: commercial
  title: ''
  type: Pricing
  url: https://stilla.ai/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.stilla.ai
- group: start
  title: ''
  type: Login
  url: https://app.stilla.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stilla.ai/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stilla.ai/legal/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/stilla
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/stillaai
- group: agent
  href: https://artifacts.apis.io/stilla/mcp/stilla-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/stilla-mcp.yml
- group: auth
  href: https://artifacts.apis.io/stilla/authentication/stilla-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stilla-authentication.yml
- group: auth
  href: https://artifacts.apis.io/stilla/scopes/stilla-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/stilla-scopes.yml
- group: agent
  href: https://artifacts.apis.io/stilla/well-known/stilla-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stilla-well-known.yml
- group: auth
  href: https://artifacts.apis.io/stilla/well-known/stilla-well-known.yml
  title: OAuth protected-resource + authorization-server metadata
  type: SecurityTxt
  url: well-known/stilla-well-known.yml
- group: agent
  href: https://artifacts.apis.io/stilla/llms/stilla-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stilla-llms.txt
- group: design
  href: https://artifacts.apis.io/stilla/conformance/stilla-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stilla-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://stilla.ai/security
- group: auth
  href: https://artifacts.apis.io/stilla/security/stilla-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/stilla-trust-center.yml
- group: auth
  title: ''
  type: Trust
  url: https://trust.stilla.ai
- group: design
  href: https://artifacts.apis.io/stilla/lifecycle/stilla-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/stilla-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/stilla/conventions/stilla-conventions.yml
  title: ''
  type: Conventions
  url: conventions/stilla-conventions.yml
- group: auth
  href: https://artifacts.apis.io/stilla/security/stilla-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stilla-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/stilla/terms/stilla-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/stilla-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/stilla/privacy/stilla-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/stilla-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/stilla/compliance/stilla-compliance.yml
  title: ''
  type: Attestations
  url: compliance/stilla-compliance.yml
- group: other
  href: https://artifacts.apis.io/stilla/eligibility/stilla-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/stilla-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/stilla/ai-preferences/stilla-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/stilla-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/stilla/data-license/stilla-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/stilla-data-license.yml
created: '2026-07-17'
description: 'Stilla is an AI teammate for the whole company — an AI agent that connects to a team''s tools (Slack, Microsoft Teams, GitHub, Linear, Notion, Google Workspace and 3,000+ more) and turns chats, meetings, and conversations into finished work: ads, code, reports, tasks, and documents. Team members mention @Stilla to delegate work, and reusable agents configured in natural language search across connected tools, take actions, transcribe meetings, and persist context in collaborative canvases. Stilla exposes a REST API and an official remote Model Context Protocol (MCP) server so external AI tools (Claude Code, Cursor, and other MCP clients) can access a workspace''s notes, decisions, and workflow outputs. Built by the team behind Shop Pay at Shopify, Stilla is SOC 2 Type II certified, GDPR compliant, and CASA Tier 2 assessed. Backed by General Catalyst.'
finops:
- has_sources: true
  method: derived
  name: Stilla Finops
  primary_unit: org
  service_category: ''
  slug: stilla-finops
  template: false
image: https://stilla.ai/favicon.svg
layout: provider
mcp_servers:
- description: Official remote MCP server that gives MCP-compatible clients (Claude Code, Cursor, Claude Desktop, etc.) authenticated access to a Stilla workspace — meeting notes, decisions, canvases, transcripts, a
  name: Stilla MCP Server
  slug: stilla
modified: '2026-07-21'
name: Stilla
nav: Providers
network: true
overview: 'Stilla is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Productivity, and Collaboration.


  Stilla''s developer surface includes documentation, getting-started guide, support, engineering blog, changelog, pricing, signup flow, and 29 more developer resources.'
plans:
- name: Stilla Plans Pricing
  plan_count: 2
  slug: stilla-plans-pricing
random_paper: 9
scopes:
- name: Stilla Scopes
  scope_count: 4
  slug: stilla-scopes
  summary_line: 4 scopes · authorizationCode/deviceCode
score:
  band: developing
  composite: 43.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.38
      facet: regulatory
      mean: 15.1
      score: 37.6
      weight: 0.15
    base: 40.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.72
  coverage:
    artifact_dirs: 27
    catalog_earned: 48.0
    catalog_earned_first_party: 8.0
    catalog_gap: 67.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 75.0
    operational_transparency: 42.9
  previous_composite: 43.7
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/stilla/stilla-2026-09-02T160859.png
security:
- kind: authentication
  name: Stilla Authentication
  slug: stilla-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Stilla Domain Security
  slug: stilla-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Stilla Trust Center
  slug: stilla-trust-center
  summary_line: SOC 2 Type II, GDPR, CASA Tier 2
slug: stilla
tags:
- Company
- Artificial Intelligence
- AI Agents
- Productivity
- Collaboration
- MCP
- Automation
- Developer Tools
- Enterprise
website: https://www.stilla.ai/
---
