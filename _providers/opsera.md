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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: half
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: RESTful JSON API for triggering and monitoring pipelines and tasks, managing users/groups, parameters, audit logs, SCM migration, and GitCustodian, authenticated with scoped JWT Personal Access Tokens
  name: Opsera API Platform
  slug: opsera-api-platform
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://opsera.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.opsera.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.opsera.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.opsera.io/readme
- group: docs
  title: ''
  type: APIReference
  url: https://docs.opsera.io/api-platform-and-integration
- group: auth
  href: https://artifacts.apis.io/opsera/authentication/opsera-authentication.yml
  title: ''
  type: Authentication
  url: authentication/opsera-authentication.yml
- group: auth
  href: https://artifacts.apis.io/opsera/scopes/opsera-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/opsera-scopes.yml
- group: agent
  href: https://artifacts.apis.io/opsera/mcp/opsera-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/opsera-mcp.yml
- group: agent
  href: https://artifacts.apis.io/opsera/llms/opsera-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/opsera-llms.txt
- group: design
  href: https://artifacts.apis.io/opsera/conventions/opsera-conventions.yml
  title: ''
  type: Conventions
  url: conventions/opsera-conventions.yml
- group: design
  href: https://artifacts.apis.io/opsera/errors/opsera-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/opsera-problem-types.yml
- group: design
  href: https://artifacts.apis.io/opsera/conformance/opsera-conformance.yml
  title: ''
  type: Conformance
  url: conformance/opsera-conformance.yml
- group: auth
  href: https://artifacts.apis.io/opsera/security/opsera-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opsera-domain-security.yml
- group: operate
  href: https://artifacts.apis.io/opsera/changelog/opsera-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/opsera-changelog.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.opsera.io/opsera-release-updates
- group: company
  title: ''
  type: Blog
  url: https://opsera.ai/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://opsera.ai/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://opsera.ai/agents/
- group: start
  title: ''
  type: Login
  url: https://portal.opsera.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://opsera.ai/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://opsera.ai/privacy/
- group: operate
  title: ''
  type: Support
  url: https://docs.opsera.io/readme/submit-a-support-ticket
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OpseraEngineering
- group: commercial
  href: https://artifacts.apis.io/opsera/terms/opsera-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/opsera-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/opsera/privacy/opsera-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/opsera-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/opsera/eligibility/opsera-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/opsera-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/opsera/ai-preferences/opsera-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/opsera-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/opsera/data-license/opsera-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/opsera-data-license.yml
created: '2026-07-17'
description: Opsera is an AI-powered unified DevOps platform that helps enterprise software teams orchestrate the full software delivery lifecycle from a single control plane. It combines declarative CI/CD pipeline automation, toolchain integration across 80%+ of common DevOps tools, DevSecOps governance and policy enforcement, and unified insights (DORA, DevEx, and security dashboards) with AI-driven analysis. Developers automate pipelines and tasks programmatically through the Opsera API Platform using scoped JWT Personal Access Tokens, and agents can drive the platform through Opsera's hosted Model Context Protocol (MCP) server. Opsera is backed by Felicis and Trinity Ventures.
image: https://opsera.ai/wp-content/uploads/2025/07/opsera-generic-social.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at agent.opsera.io over HTTP; 11 tools listed.
  name: Opsera MCP Server
  slug: opsera-ai-agent
modified: '2026-07-20'
name: Opsera
nav: Providers
network: true
overview: 'Opsera is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, DevOps, CI/CD, DevSecOps, and Pipeline Orchestration.


  Opsera''s developer surface includes documentation, getting-started guide, API reference, authentication, changelog, engineering blog, pricing, and 21 more developer resources.'
random_paper: 10
scopes:
- name: Opsera Scopes
  scope_count: 2
  slug: opsera-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 35.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    base: 33.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.18
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 6.3
    developer_ergonomics: 46.5
    discoverability: 75.0
    operational_transparency: 19.0
  previous_composite: 35.2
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
screenshot: https://apis.io/screenshots/opsera/opsera-2026-08-07T190746.png
security:
- kind: authentication
  name: Opsera Authentication
  slug: opsera-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Opsera Domain Security
  slug: opsera-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: opsera
tags:
- Company
- DevOps
- CI/CD
- DevSecOps
- Pipeline Orchestration
- Developer Tools
- Software Delivery
- Governance
- MCP
- AI Agents
website: https://opsera.ai
---
