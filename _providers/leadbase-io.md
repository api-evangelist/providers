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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 65.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 101
  human_in_the_loop: 2
  name: Leadbase Agentic Access
  operation_count: 202
  slug: leadbase-io-agentic-access
  summary_line: 202 operations · 101 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: Remote Streamable HTTP MCP server for AI clients. It exposes the tools tools_directory, tools_search, tools_describe, tools_run and billing_get plus the leadbase://guide resource, with OAuth (mcp:read
  name: Leadbase MCP Server
  slug: leadbase-mcp-server
- baseURL: https://www.leadbase.io
  baseurl_source: declared
  description: The Operations API from Leadbase, for operations.
  name: Leadbase Operations API
  slug: leadbase-io-operations-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/leadbase-io/llms/leadbase-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leadbase-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/leadbase-io/agentic-access/leadbase-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/leadbase-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/leadbase-io/rate-limits/leadbase-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/leadbase-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/leadbase-io/plans/leadbase-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/leadbase-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/leadbase-io/rules/leadbase-io-rules.yml
  title: ''
  type: Spectral
  url: rules/leadbase-io-rules.yml
- group: agent
  href: https://artifacts.apis.io/leadbase-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/leadbase-io/conventions/leadbase-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/leadbase-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/leadbase-io/conventions/leadbase-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/leadbase-io-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.leadbase.io/legal/security
- group: auth
  href: https://artifacts.apis.io/leadbase-io/security/leadbase-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/leadbase-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/leadbase-io/security/leadbase-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/leadbase-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/leadbase-io/scopes/leadbase-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/leadbase-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/leadbase-io/lifecycle/leadbase-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/leadbase-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/leadbase-io/errors/leadbase-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/leadbase-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/leadbase-io/conformance/leadbase-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/leadbase-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/leadbase-io/a2a/leadbase-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/leadbase-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/leadbase-io/mcp/leadbase-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/leadbase-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/leadbase-io/mcp/leadbase-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/leadbase-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/leadbase-io/well-known/leadbase-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/leadbase-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/leadbase-io/hosts/leadbase-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/leadbase-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/leadbase-io/integrations/leadbase-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/leadbase-io-integration-edges.yml
- group: auth
  title: ''
  type: Security
  url: https://www.leadbase.io:443/legal/security
- group: auth
  href: https://artifacts.apis.io/leadbase-io/authentication/leadbase-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/leadbase-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/leadbase-io/security/leadbase-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leadbase-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.leadbase.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.leadbase.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.leadbase.io/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.leadbase.io/docs/getting-started
- group: company
  title: ''
  type: Blog
  url: https://www.leadbase.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.leadbase.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.leadbase.io/auth/signup
- group: start
  title: ''
  type: Login
  url: https://www.leadbase.io/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.leadbase.io/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.leadbase.io/legal/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.leadbase.io/contact
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.leadbase.io/legal/privacy-center/data-request
- group: other
  title: ''
  type: Subprocessors
  url: https://www.leadbase.io/legal/dpa
- group: other
  title: ''
  type: DataResidency
  url: https://www.leadbase.io/legal/security
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.leadbase.io/legal/security
created: '2026-12-25'
description: Leadbase is a European B2B lead-generation and data-enrichment platform operated by Workbase Platforms Sp. z o.o. It lets sales teams search a company and people index, find verified work emails and direct phone numbers, research accounts with AI, and keep the results in shared Sheets. The same workspace, credit billing and idempotency rules are exposed through a public OpenAPI 3.1 HTTP API (API key or OAuth) and a remote Streamable HTTP MCP server that gives AI clients typed access to its catalog of direct data endpoints.
image: https://www.leadbase.io/images/desktop-wallpaper.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at www.leadbase.io over streamable HTTP requiring OAuth; 5 tools listed.
  name: Leadbase MCP Server
  slug: leadbase
modified: '2026-12-25'
name: Leadbase
nav: Providers
network: true
overview: 'Leadbase publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Operations API, and 1 more. Tagged areas include Company, Lead Generation, B2B Data, Data Enrichment, and Sales Intelligence.


  The Leadbase catalog on APIs.io includes 1 Spectral governance ruleset.


  Leadbase''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, and 32 more developer resources.'
plans:
- name: Leadbase Plans Pricing
  plan_count: 3
  slug: leadbase-io-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 1
  name: Leadbase Rate Limits
  slug: leadbase-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Leadbase API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: leadbase-io-rules
scopes:
- name: Leadbase Scopes
  scope_count: 3
  slug: leadbase-io-scopes
  summary_line: 3 scopes
score:
  band: strong
  composite: 59.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.84
      facet: regulatory
      mean: 15.1
      score: 60.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.35
  coverage:
    artifact_dirs: 23
    catalog_earned: 61.5
    catalog_earned_first_party: 20.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 57.0
    developer_ergonomics: 48.3
    discoverability: 85.0
    operational_transparency: 28.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 60.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Leadbase Authentication
  slug: leadbase-io-authentication
  summary_line: apiKey/openIdConnect · 2 schemes
- kind: domain-security
  name: Leadbase Domain Security
  slug: leadbase-io-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Leadbase Vulnerability Disclosure
  slug: leadbase-io-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Leadbase Trust Center
  slug: leadbase-io-trust-center
  summary_line: SOC 2 Type II, ISO 27001
skill_count: 3
skills:
- name: bulk-enrichment
  slug: leadbase-io-bulk-enrichment
  url: https://artifacts.apis.io/leadbase-io/skills/leadbase-io-bulk-enrichment.md
- name: find-contact-details
  slug: leadbase-io-find-contact-details
  url: https://artifacts.apis.io/leadbase-io/skills/leadbase-io-find-contact-details.md
- name: run-catalog-tool
  slug: leadbase-io-run-catalog-tool
  url: https://artifacts.apis.io/leadbase-io/skills/leadbase-io-run-catalog-tool.md
slug: leadbase-io
tags:
- Company
- Lead Generation
- B2B Data
- Data Enrichment
- Sales Intelligence
- MCP
- AI Agents
- Prospecting
website: https://www.leadbase.io/
---
