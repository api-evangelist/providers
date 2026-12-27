---
access_model:
  confidence: medium
  label: Paid, sales-onboarded
  onboarding: unknown
  pricing: paid
  public: true
  source:
  - https://reevo.ai/pricing
  - https://help.reevo.ai/Data-management-and-migration/Integrations-With-Other-Tools
  - https://help.reevo.ai/AI-and-productivity/Reevo-MCP
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 53.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Reevo's permission-scoped public REST API. Endpoints cover account and contact upsert, accounts (create/update/get/search-by-domain), contacts (get/search), opportunities (create/update/get/search/shi
  name: Reevo Public REST API
  slug: reevo-public-rest-api
- description: 'Reevo''s remote Model Context Protocol server. An MCP client POSTs to https://mcp.reevo.ai/mcp over MCP streamable-HTTP transport with OAuth 2.0 authorization (dynamic client registration, PKCE S256). '
  name: Reevo MCP Server
  slug: reevo-mcp-server
artifact_total: 11
asyncapis:
- description: ''
  name: Reevo Webhooks
  slug: reevo-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://www.reevo.ai
- group: docs
  title: ''
  type: Documentation
  url: https://help.reevo.ai
- group: docs
  title: ''
  type: APIReference
  url: https://help.reevo.ai/Data-management-and-migration/Integrations-With-Other-Tools
- group: start
  title: ''
  type: GettingStarted
  url: https://help.reevo.ai/Getting-started/Onboarding
- group: operate
  title: ''
  type: Support
  url: https://help.reevo.ai
- group: commercial
  title: ''
  type: Pricing
  url: https://www.reevo.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.reevo.ai/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.reevo.ai/release-notes
- group: operate
  href: https://artifacts.apis.io/reevo/changelog/reevo-changelog.yml
  title: Reevo release-notes changelog (harvested)
  type: ChangeLog
  url: changelog/reevo-changelog.yml
- group: start
  title: ''
  type: Login
  url: https://app.reevo.ai/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.reevo.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.reevo.ai/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ReevoAI
- group: auth
  title: Published compliance posture (SOC 2, ISO 27001)
  type: Compliance
  url: https://www.reevo.ai/pricing
- group: agent
  href: https://artifacts.apis.io/reevo/mcp/reevo-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/reevo-mcp.yml
- group: build
  href: https://artifacts.apis.io/reevo/mcp/reevo-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/reevo-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/reevo/a2a/reevo-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/reevo-a2a.yml
- group: agent
  href: https://artifacts.apis.io/reevo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/reevo/llms/reevo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reevo-llms.txt
- group: agent
  href: https://artifacts.apis.io/reevo/well-known/reevo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/reevo-well-known.yml
- group: auth
  href: https://artifacts.apis.io/reevo/authentication/reevo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/reevo-authentication.yml
- group: auth
  href: https://artifacts.apis.io/reevo/scopes/reevo-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/reevo-scopes.yml
- group: design
  href: https://artifacts.apis.io/reevo/conventions/reevo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/reevo-conventions.yml
- group: design
  href: https://artifacts.apis.io/reevo/errors/reevo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/reevo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/reevo/data-model/reevo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/reevo-data-model.yml
- group: design
  href: https://artifacts.apis.io/reevo/conformance/reevo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/reevo-conformance.yml
- group: design
  href: https://artifacts.apis.io/reevo/lifecycle/reevo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/reevo-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/reevo/asyncapi/reevo-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/reevo-webhooks.yml
- group: commercial
  href: https://artifacts.apis.io/reevo/plans/reevo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/reevo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/reevo/rate-limits/reevo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/reevo-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/reevo/security/reevo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reevo-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/reevo/terms/reevo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/reevo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/reevo/privacy/reevo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/reevo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/reevo/compliance/reevo-compliance.yml
  title: ''
  type: Attestations
  url: compliance/reevo-compliance.yml
- group: other
  href: https://artifacts.apis.io/reevo/eligibility/reevo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/reevo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/reevo/ai-preferences/reevo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/reevo-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/reevo/data-license/reevo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/reevo-data-license.yml
created: '2026-07-17'
description: 'Reevo is an AI-native revenue platform ("revenue operating system") that consolidates the sales workflow into one system across four products: Find (lead sourcing, enrichment, routing and scoring), Engage (email sequences, dialing, inbox and meeting prep), Win (deal monitoring, smart task logging and coaching) and Foundation (a native CRM with an AI copilot, reporting, workflows and integrations). It helps GTM teams eliminate tool sprawl and automate repetitive sales work. Backed by Kleiner Perkins and Khosla Ventures. Reevo ships two callable surfaces: a permission-scoped public REST API at https://api.reevo.ai/api/v1/public authenticated with an x-api-key header (accounts, contacts, opportunities, tasks, manual activities, users, mailboxes and sequence enrollments), and a remote Model Context Protocol server at https://mcp.reevo.ai/mcp that exposes roughly 30 CRM tools over streamable-HTTP with OAuth 2.0 and granular read/create/update scopes. Neither surface publishes an
  OpenAPI or AsyncAPI definition — the contract is documented in prose in the Reevo Knowledge Base.'
finops:
- has_sources: true
  method: derived
  name: Reevo Finops
  primary_unit: ''
  service_category: ''
  slug: reevo-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/reevo.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.reevo.ai over streamable HTTP requiring OAuth; 30 tools listed.
  name: Reevo MCP
  slug: reevo-mcp
modified: '2026-08-13'
name: Reevo
nav: Providers
network: true
overview: 'Reevo is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Sales, CRM, and Revenue Operations.


  The Reevo catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Reevo''s developer surface includes documentation, API reference, getting-started guide, support, pricing, engineering blog, changelog, and 30 more developer resources.'
plans:
- name: Reevo Plans Pricing
  plan_count: 3
  slug: reevo-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: Reevo Rate Limits
  slug: reevo-rate-limits
scopes:
- name: Reevo Scopes
  scope_count: 22
  slug: reevo-scopes
  summary_line: 22 scopes · authorizationCode
score:
  band: developing
  composite: 51.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.44
      facet: regulatory
      mean: 15.1
      score: 31.4
      weight: 0.15
    base: 49.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.73
  coverage:
    artifact_dirs: 32
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 53.5
    discoverability: 75.0
    operational_transparency: 26.2
  previous_composite: 51.7
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/reevo/reevo-2026-08-17T081502.png
security:
- kind: authentication
  name: Reevo Authentication
  slug: reevo-authentication
  summary_line: apiKey/oauth2/openIdConnect · 3 schemes
- kind: domain-security
  name: Reevo Domain Security
  slug: reevo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Reevoai
  slug: reevo-reevoai
  url: https://artifacts.apis.io/reevo/skills/reevo-reevoai.md
slug: reevo
tags:
- Company
- Artificial Intelligence
- Sales
- CRM
- Revenue Operations
- Sales Automation
- Lead Generation
- Agents
- MCP
- Sales Engagement
- A2A
website: https://www.reevo.ai
---
