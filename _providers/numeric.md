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
  score: 31.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: OAuth-protected Model Context Protocol server exposing Numeric's close-automation toolkit to AI agents. Streamable-HTTP MCP endpoint at api.numeric.io/mcp, guarded by OAuth 2.0 / OIDC (auth.numeric.io
  name: Numeric MCP API
  slug: numeric-mcp-api
artifact_total: 5
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://numeric.substack.com/feed
- group: company
  title: ''
  type: Website
  url: https://www.numeric.io
- group: docs
  title: ''
  type: Documentation
  url: https://www.numeric.io/claude-skills-library
- group: company
  title: ''
  type: Blog
  url: https://numeric.substack.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.numeric.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.numeric.io/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.numeric.io/legal/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://app.numeric.io
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/numeric-io
- group: agent
  href: https://artifacts.apis.io/numeric/mcp/numeric-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/numeric-mcp.yml
- group: agent
  href: https://artifacts.apis.io/numeric/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/numeric/authentication/numeric-authentication.yml
  title: ''
  type: Authentication
  url: authentication/numeric-authentication.yml
- group: auth
  href: https://artifacts.apis.io/numeric/scopes/numeric-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/numeric-scopes.yml
- group: agent
  href: https://artifacts.apis.io/numeric/well-known/numeric-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/numeric-well-known.yml
- group: design
  href: https://artifacts.apis.io/numeric/conformance/numeric-conformance.yml
  title: ''
  type: Conformance
  url: conformance/numeric-conformance.yml
- group: agent
  href: https://artifacts.apis.io/numeric/llms/numeric-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/numeric-llms.txt
- group: auth
  href: https://artifacts.apis.io/numeric/security/numeric-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/numeric-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/numeric/terms/numeric-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/numeric-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/numeric/privacy/numeric-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/numeric-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/numeric/eligibility/numeric-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/numeric-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/numeric/data-license/numeric-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/numeric-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/numeric-io/mcp-community
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/numeric-io/the-data-relay
created: '2026-07-17'
description: Numeric is an AI close-automation platform that unifies close management, financial reporting, and cash operations for complex, high-volume accounting teams (customers include Brex, Plaid, and Stash). Its products span close checklists and account reconciliation, cash matching and journal-entry automation with bank integrations, and an analytics suite for flux/variance analysis and CFO-ready reporting. Numeric's programmable surface is an OAuth 2.0 / OIDC-protected Model Context Protocol (MCP) server at api.numeric.io/mcp, paired with a published library of Claude Agent Skills ("Numeric Toolkit") that automate month-end close, accruals, reconciliation, audit evidence export, and board-ready reporting. Backed by IVP and Menlo Ventures.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/numeric.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.numeric.io over HTTP.
  name: Numeric MCP Server
  slug: numeric
modified: '2026-10-06'
name: Numeric
nav: Providers
network: true
overview: 'Numeric is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Accounting, Financial Close, and Reconciliation.


  Numeric''s developer surface includes documentation, engineering blog, pricing, authentication, and 19 more developer resources.'
random_paper: 35
scopes:
- name: Numeric Scopes
  scope_count: 4
  slug: numeric-scopes
  summary_line: 4 scopes · authorizationCode/deviceCode
score:
  band: thin
  composite: 28.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    base: 26.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.39
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 75.0
    operational_transparency: 4.8
  previous_composite: 28.4
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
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
screenshot: https://apis.io/screenshots/numeric/numeric-2026-08-07T185732.png
security:
- kind: authentication
  name: Numeric Authentication
  slug: numeric-authentication
  summary_line: oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: Numeric Domain Security
  slug: numeric-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: numeric
tags:
- Company
- Fintech
- Accounting
- Financial Close
- Reconciliation
- MCP
- Agent Skills
- OAuth
- Authentication
website: https://www.numeric.io
---
