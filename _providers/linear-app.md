---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: true
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.3
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Linear Agentic Access
  operation_count: 2
  slug: linear-app-agentic-access
  summary_line: 2 operations · 2 acting
api_count: 4
apis:
- description: 'Single GraphQL endpoint exposing Linear''s full data model - issues, projects, initiatives, cycles, teams, users, comments, documents, customers, customer requests, and more. Auth via OAuth 2.0 Bearer '
  name: Linear GraphQL API
  slug: linear-graphql-api
- description: Outbound webhooks for data-change events across Issues, Issue attachments, Issue comments, Issue labels, Comment reactions, Projects, Project updates, Documents, Initiatives, Initiative updates, Cycle
  name: Linear Webhooks
  slug: linear-webhooks
- description: OAuth 2.0 authorization-code and PKCE flows for third-party apps. Authorize at https://linear.app/oauth/authorize, exchange tokens at https://api.linear.app/oauth/token. Scopes include read, write, is
  name: Linear OAuth 2.0
  slug: linear-oauth
- description: Capabilities for AI agents to operate as first-class actors inside Linear - Agent Interaction Guidelines (AIG), signals, and best-practice patterns for interacting with users and issues.
  name: Linear Agents API
  slug: linear-agents-api
artifact_total: 27
common:
- group: commercial
  href: https://artifacts.apis.io/linear-app/plans/linear-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/linear-app-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/linear-app/finops/linear-app-finops.yml
  title: ''
  type: FinOps
  url: finops/linear-app-finops.yml
- group: agent
  href: https://artifacts.apis.io/linear-app/agentic-access/linear-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/linear-app-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/linear-app/scopes/linear-app-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/linear-app-scopes.yml
- group: auth
  href: https://artifacts.apis.io/linear-app/security/linear-app-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/linear-app-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/linear-app/security/linear-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/linear-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/linear-app/security/linear-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linear-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://linear.app
- group: start
  title: ''
  type: Signup
  url: https://linear.app/signup
- group: start
  title: ''
  type: Login
  url: https://linear.app/login
- group: docs
  title: ''
  type: Documentation
  url: https://linear.app/docs
- group: docs
  title: ''
  type: APIReference
  url: https://linear.app/developers
- group: docs
  title: ''
  type: APIReference
  url: https://linear.app/developers/graphql
- group: auth
  title: ''
  type: Authentication
  url: https://linear.app/developers/oauth-2-0-authentication
- group: build
  title: ''
  type: SDKs
  url: https://linear.app/developers/sdk
- group: design
  title: ''
  type: Webhooks
  url: https://linear.app/developers/webhooks
- group: other
  title: ''
  type: Agents
  url: https://linear.app/developers/agents
- group: operate
  title: ''
  type: RateLimits
  url: https://linear.app/developers/rate-limiting
- group: operate
  title: ''
  type: StatusPage
  url: https://linearstatus.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://linear.app/pricing
- group: other
  title: ''
  type: Enterprise
  url: https://linear.app/enterprise
- group: other
  title: ''
  type: Startups
  url: https://linear.app/startups
- group: other
  title: ''
  type: Sales
  url: https://linear.app/contact/sales
- group: auth
  title: ''
  type: Security
  url: https://linear.app/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://linear.app/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://linear.app/terms
- group: other
  title: ''
  type: DPA
  url: https://linear.app/dpa
- group: operate
  title: ''
  type: ChangeLog
  url: https://linear.app/changelog
- group: company
  title: ''
  type: Blog
  url: https://linear.app/blog
- group: operate
  title: ''
  type: Slack
  url: https://linear.app/join-slack
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/linear
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/linear/linear
- group: company
  title: ''
  type: X (Twitter)
  url: https://x.com/linear
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@linear
- group: auth
  title: ''
  type: APIKeys
  url: https://linear.app/settings/api
- group: agent
  title: ''
  type: LlmsText
  url: https://linear.app/llms.txt
- group: commercial
  href: https://artifacts.apis.io/linear-app/terms/linear-app-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/linear-app-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/linear-app/privacy/linear-app-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/linear-app-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/linear-app/compliance/linear-app-compliance.yml
  title: ''
  type: Attestations
  url: compliance/linear-app-compliance.yml
- group: other
  href: https://artifacts.apis.io/linear-app/eligibility/linear-app-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/linear-app-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/linear-app/ai-preferences/linear-app-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/linear-app-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/linear-app/data-license/linear-app-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/linear-app-data-license.yml
created: '2026-05-23'
description: Linear is an issue tracking and product development platform for software teams covering Intake, Plan, Build, Diffs (code review), and Monitor. The public developer surface is a GraphQL API at https://api.linear.app/graphql with OAuth 2.0 and personal API key auth, signed webhooks, a TypeScript SDK, an Agent SDK / Agent Interaction Guidelines for AI agents, and integrations with GitHub, Slack, Figma, Cursor, Codex, GitHub Copilot, and others. Serves 25,000+ product teams.
features:
- GraphQL API at https://api.linear.app/graphql with full introspection
- OAuth 2.0 with PKCE plus personal API key auth
- Strongly-typed TypeScript SDK (v2.x) with webhook helpers
- HMAC-SHA256 signed webhooks via Linear-Signature header
- 15+ webhook resource types (Issues, Projects, Initiatives, Cycles, Customers, etc.)
- Apollo Studio playground for live schema exploration
- Agents framework with Agent Interaction Guidelines
- Native integrations with GitHub, Slack, Figma, Sentry, Zendesk
- AI agent integrations including Codex, GitHub Copilot, Cursor
- Triage inbox for routing intake into actionable issues
- Diffs for structural code review visualization
- Mobile apps for iOS and Android
- 25,000+ product teams using Linear
finops:
- has_sources: false
  method: generated
  name: Linear Finops
  primary_unit: ''
  service_category: API
  slug: linear-app-finops
  template: true
graphqls:
- description: 'Single GraphQL endpoint exposing Linear''s full data model - issues, projects, initiatives, cycles, teams, users, comments, documents, customers, customer requests, and more. Auth via OAuth 2.0 Bearer '
  name: Linear GraphQL API
  slug: linear-app-graphql
image: https://linear.app/static/og/homepage.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.linear.app over HTTP.
  name: Linear MCP Server
  slug: linear-app
modified: '2026-05-23'
name: Linear
nav: Providers
network: true
overview: 'Linear is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Project Management, Issue Tracking, Productivity, Software-as-a-Service, and GraphQL.


  Linear''s developer surface includes signup flow, documentation, API reference, authentication, pricing, changelog, engineering blog, and 35 more developer resources.'
plans:
- name: Linear Plans Pricing
  plan_count: 1
  slug: linear-app-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 2
  name: Linear Rate Limits
  slug: linear-app-rate-limits
scopes:
- name: Linear Scopes
  scope_count: 4
  slug: linear-app-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: developing
  composite: 39.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    base: 35.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.61
  coverage:
    artifact_dirs: 22
    catalog_earned: 34.0
    catalog_earned_first_party: 0.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 42.9
    discoverability: 63.3
    operational_transparency: 59.5
  previous_composite: 39.6
  provenance:
    agentic_access: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/linear-app/linear-app-2026-06-20T184548.png
security:
- kind: domain-security
  name: Linear Domain Security
  slug: linear-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Linear Vulnerability Disclosure
  slug: linear-app-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Linear Trust Center
  slug: linear-app-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: linear-app
tags:
- Project Management
- Issue Tracking
- Productivity
- Software-as-a-Service
- GraphQL
- Developer Tools
- Agents
website: https://linear.app
---
