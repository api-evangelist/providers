---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: platform
    auth_clarity: served
    cli: three_quarters
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 68.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: 40rty Agentic Access
  operation_count: 3
  slug: 40rty-ai-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- description: Remote Streamable HTTP MCP server with no authentication exposing the storefront audit as audit_store, get_report and preview_listing tools, each with an output schema and an MCP Apps report view.
  name: AgentIQ Audit MCP Server
  slug: agentiq-audit-mcp
- description: Read-only documentation MCP server with no sign-in offering search_docs and fetch_doc over 40rty and AgentIQ documentation.
  name: 40rty Documentation MCP Server
  slug: docs-mcp
- description: 'OAuth-protected Streamable HTTP MCP server that lets an assistant operate AgentIQ and Autopilot for the Shopify store that authorized it: catalog audits, products needing work, rankings, planned runs,'
  name: AgentIQ for Shopify MCP Server
  slug: agentiq-mcp
- description: AMS builds an agentic webpage for each visitor, composed by an agent out of the store's own React components, delivered through the @40rty/ams-sdk, @40rty/ams-ui and the forty CLI.
  name: AMS (Agentic Management System)
  slug: ams
- baseURL: https://audit.40rty.ai
  baseurl_source: declared
  description: Audit a storefront and read its report.
  name: 40rty Audit API
  slug: 40rty-ai-audit-api
artifact_total: 20
common:
- group: agent
  href: https://artifacts.apis.io/40rty-ai/agentic-access/40rty-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/40rty-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/40rty-ai/rate-limits/40rty-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/40rty-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/40rty-ai/plans/40rty-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/40rty-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/40rty-ai/rules/40rty-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/40rty-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/40rty-ai/json-ld/40rty-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/40rty-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/40rty-ai/vocabulary/40rty-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/40rty-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/40rty-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/40rty-ai/data-model/40rty-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/40rty-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/40rty-ai/components/40rty-ai-components.yml
  title: ''
  type: Components
  url: components/40rty-ai-components.yml
- group: build
  href: https://artifacts.apis.io/40rty-ai/cli/40rty-ai-cli.yml
  title: ''
  type: CLI
  url: cli/40rty-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/40rty-ai/conventions/40rty-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/40rty-ai-conventions.yml
- group: start
  href: https://artifacts.apis.io/40rty-ai/sandbox/40rty-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/40rty-ai-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/40rty-ai/security/40rty-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/40rty-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/40rty-ai/authentication/40rty-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/40rty-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/40rty-ai/scopes/40rty-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/40rty-ai-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://audit.40rty.ai/developers
- group: design
  href: https://artifacts.apis.io/40rty-ai/lifecycle/40rty-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/40rty-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/40rty-ai/errors/40rty-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/40rty-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/40rty-ai/conformance/40rty-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/40rty-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/40rty-ai/llms/40rty-ai-skills-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/40rty-ai-skills-llms.txt
- group: agent
  href: https://artifacts.apis.io/40rty-ai/llms/40rty-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/40rty-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/40rty-ai/llms/40rty-ai-docs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/40rty-ai-docs-llms.txt
- group: agent
  href: https://artifacts.apis.io/40rty-ai/llms/40rty-ai-audit-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/40rty-ai-audit-llms.txt
- group: build
  href: https://artifacts.apis.io/40rty-ai/mcp/40rty-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/40rty-ai-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/40rty-ai/well-known/40rty-ai-skills-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/40rty-ai-skills-security.txt
- group: auth
  href: https://artifacts.apis.io/40rty-ai/well-known/40rty-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/40rty-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/40rty-ai/well-known/40rty-ai-audit-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/40rty-ai-audit-security.txt
- group: agent
  href: https://artifacts.apis.io/40rty-ai/well-known/40rty-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/40rty-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/40rty-ai/hosts/40rty-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/40rty-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/40rty-ai/integrations/40rty-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/40rty-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/40rty-ai/vendors/40rty-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/40rty-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/40rty-ai/packages/40rty-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/40rty-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/40rty-ai/packages/40rty-ai-packages.yml
  title: ''
  type: Packages
  url: packages/40rty-ai-packages.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.40rty.ai
- group: auth
  href: https://artifacts.apis.io/40rty-ai/security/40rty-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/40rty-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/40rty-ai/security/40rty-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/40rty-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://40rty.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.40rty.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://audit.40rty.ai/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.40rty.ai/quickstart
- group: company
  title: ''
  type: Blog
  url: https://40rty.ai/blog
- group: start
  title: ''
  type: Login
  url: https://app.40rty.ai/login
- group: commercial
  title: ''
  type: Pricing
  url: https://40rty.ai/pricing.md
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://40rty.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://40rty.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://40rty.ai/help
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/40RTY-ai
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://40rty.ai/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://40rty.ai/privacy
created: '2026-12-24'
description: 40rty (40rty Ltd) builds AgentIQ, a Shopify-native agentic commerce management app that audits, optimizes and tracks product catalogs so AI shopping agents such as ChatGPT, Gemini, Perplexity and Copilot can find, understand and recommend a merchant's products. Its free AgentIQ Audit API and MCP server score any storefront's readiness for AI shopping agents with no account or key; an OAuth MCP server operates AgentIQ and Autopilot for an installed store; and AMS (SDK, UI components and the forty CLI) builds agent-composed storefront pages.
image: https://40rty.ai/icon-192.png
json_schemas:
- name: AuditSummary
  property_count: 11
  slug: 40rty-ai-audit-summary
- name: ListingPreview
  property_count: 8
  slug: 40rty-ai-listing-preview
- name: Running
  property_count: 5
  slug: 40rty-ai-running
jsonld:
- class_count: 4
  name: 40Rty Ai Context
  property_count: 24
  slug: 40rty-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at audit.40rty.ai.
  name: 40rty MCP servers
  slug: 40rty-mcp-servers
modified: '2026-12-24'
name: 40rty
nav: Providers
network: true
overview: '40rty publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Audit API, and 4 more. Tagged areas include Company, Agentic Commerce, Shopify, E-Commerce, and AI Agents.


  The 40rty catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  40rty''s developer surface includes CLI, sandbox, authentication, documentation, API reference, getting-started guide, engineering blog, and 42 more developer resources.'
plans:
- name: 40rty Plans Pricing
  plan_count: 4
  slug: 40rty-ai-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 5
  name: 40rty Rate Limits
  slug: 40rty-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: 40rty API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: 40rty-ai-rules
scopes:
- name: 40rty Scopes
  scope_count: 1
  slug: 40rty-ai-scopes
  summary_line: 1 scope
score:
  band: exemplar
  composite: 71.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.37
      facet: regulatory
      mean: 15.1
      score: 50.9
      weight: 0.15
    base: 65.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.25
  coverage:
    artifact_dirs: 29
    catalog_earned: 83.8
    catalog_earned_first_party: 24.0
    catalog_gap: 31.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 74.8
    developer_ergonomics: 86.0
    discoverability: 85.0
    operational_transparency: 50.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 50.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: 40rty Authentication
  slug: 40rty-ai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: 40rty Domain Security
  slug: 40rty-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: 40rty Vulnerability Disclosure
  slug: 40rty-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: audit-store-for-ai-agents
  slug: 40rty-ai-audit-store
  url: https://artifacts.apis.io/40rty-ai/skills/40rty-ai-audit-store.md
- name: preview-agentic-listing
  slug: 40rty-ai-preview-listing
  url: https://artifacts.apis.io/40rty-ai/skills/40rty-ai-preview-listing.md
slug: 40rty-ai
tags:
- Company
- Agentic Commerce
- Shopify
- E-Commerce
- AI Agents
- MCP
- Answer Engine Optimization
- Product Catalog
website: https://40rty.ai/
---
