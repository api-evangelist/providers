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
  dimensions:
    agent_card: false
    agent_skills: partial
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
  score: 28.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Hosted Model Context Protocol server (15 tools) plus REST API for compiling and querying codebase context: architecture overviews, code maps, file and symbol documentation, source retrieval, changelog'
  name: Driver Platform API & MCP Server
  slug: driver-platform-api-mcp-server
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/driver/plans/driver-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/driver-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.driver.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.driver.ai/docs
- group: docs
  title: ''
  type: Documentation
  url: https://www.driver.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.driver.ai/docs/mcp-tools
- group: start
  title: ''
  type: GettingStarted
  url: https://www.driver.ai/docs/introduction-to-driver
- group: operate
  title: ''
  type: Support
  url: https://support.driver.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.driver.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/driver-ai
- group: commercial
  title: ''
  type: Pricing
  url: https://www.driver.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.driver.ai/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.driver.ai/privacy-policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.driver.ai/
- group: agent
  href: https://artifacts.apis.io/driver/mcp/driver-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/driver-mcp.yml
- group: auth
  href: https://artifacts.apis.io/driver/authentication/driver-authentication.yml
  title: ''
  type: Authentication
  url: authentication/driver-authentication.yml
- group: auth
  href: https://artifacts.apis.io/driver/scopes/driver-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/driver-scopes.yml
- group: design
  href: https://artifacts.apis.io/driver/conventions/driver-conventions.yml
  title: ''
  type: Conventions
  url: conventions/driver-conventions.yml
- group: operate
  href: https://artifacts.apis.io/driver/changelog/driver-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/driver-changelog.yml
- group: design
  href: https://artifacts.apis.io/driver/lifecycle/driver-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/driver-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/driver/conformance/driver-conformance.yml
  title: ''
  type: Conformance
  url: conformance/driver-conformance.yml
- group: agent
  href: https://artifacts.apis.io/driver/well-known/driver-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/driver-well-known.yml
- group: auth
  href: https://artifacts.apis.io/driver/security/driver-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/driver-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/driver/llms/driver-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/driver-llms.txt
- group: commercial
  href: https://artifacts.apis.io/driver/terms/driver-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/driver-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/driver/privacy/driver-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/driver-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/driver/compliance/driver-compliance.yml
  title: ''
  type: Attestations
  url: compliance/driver-compliance.yml
- group: other
  href: https://artifacts.apis.io/driver/eligibility/driver-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/driver-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/driver/ai-preferences/driver-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/driver-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/driver/data-license/driver-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/driver-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/driver-ai/driver-mcp-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/driver-ai/driver-sdlc-plugin
created: '2026-07-17'
description: Driver is an AI platform that compiles exhaustive, structured context for codebases so AI coding agents and engineers can understand architecture, dependencies, and history without manually assembling context. It analyzes repositories, generates symbol-complete technical documentation, and keeps it synchronized as code changes, exposing the result through a hosted Model Context Protocol (MCP) server (15 tools) and a REST API. Driver integrates with Claude Code, Cursor, and VS Code + Copilot, supports multi-repository and multi-branch codebases, and offers enterprise SSO (SAML 2.0), SCIM 2.0 provisioning, machine identities, and single-tenant/FedRAMP deployment options. Backed by GV and Techstars.
image: https://www.driver.ai/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.us1.driverai.com over HTTP; 15 tools listed.
  name: Driver MCP Server
  slug: driver-mcp
modified: '2026-07-18'
name: Driver
nav: Providers
network: true
overview: 'Driver is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Developer Tools, Code Documentation, and MCP.


  Driver''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, authentication, and 24 more developer resources.'
plans:
- name: Driver Plans Pricing
  plan_count: 3
  slug: driver-plans-pricing
random_paper: 12
scopes:
- name: Driver Scopes
  scope_count: 3
  slug: driver-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: thin
  composite: 38.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.28
      facet: regulatory
      mean: 15.1
      score: 30.3
      weight: 0.15
    base: 35.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.15
  coverage:
    artifact_dirs: 21
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 50.5
    discoverability: 75.0
    operational_transparency: 19.0
  previous_composite: 38.2
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/driver/driver-2026-07-25T212415.png
security:
- kind: authentication
  name: Driver Authentication
  slug: driver-authentication
  summary_line: oauth2/http/apiKey · 4 schemes
- kind: domain-security
  name: Driver Domain Security
  slug: driver-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Driver Trust Center
  slug: driver-trust-center
  summary_line: trust center published
slug: driver
tags:
- Company
- Artificial Intelligence
- Developer Tools
- Code Documentation
- MCP
- Codebase Intelligence
- Agents
- Developer Experience
website: https://www.driver.ai
---
