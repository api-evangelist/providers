---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 61.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 485
  human_in_the_loop: 21
  name: Dench Agentic Access
  operation_count: 867
  slug: denchcom-agentic-access
  summary_line: 867 operations · 485 acting · 21 human-in-the-loop
api_count: 2
apis:
- baseURL: https://www.dench.com/api/v2
  baseurl_source: declared
  description: Accounts operations.
  name: Dench Accounts API
  slug: denchcom-accounts-api
- baseURL: https://www.dench.com/api/v1
  baseurl_source: declared
  description: Agent Config operations.
  name: Dench Agent Config API
  slug: denchcom-agent-config-api
- baseURL: https://www.dench.com/api/v1
  baseurl_source: declared
  description: Auth operations.
  name: Dench Auth API
  slug: denchcom-auth-api
- baseURL: https://www.dench.com/api/v2
  baseurl_source: declared
  description: Automations operations.
  name: Dench Automations API
  slug: denchcom-automations-api
- baseURL: https://www.dench.com/api/v1
  baseurl_source: declared
  description: Billing operations.
  name: Dench Billing API
  slug: denchcom-billing-api
- baseURL: https://www.dench.com/api/v1
  baseurl_source: declared
  description: Browser operations.
  name: Dench Browser API
  slug: denchcom-browser-api
- baseURL: https://www.dench.com/api/v2
  baseurl_source: declared
  description: Connections operations.
  name: Dench Connections API
  slug: denchcom-connections-api
- baseURL: https://www.dench.com/api/v2
  baseurl_source: declared
  description: Contacts operations.
  name: Dench Contacts API
  slug: denchcom-contacts-api
- baseURL: https://www.dench.com/api/v1
  baseurl_source: declared
  description: Email operations.
  name: Dench Email API
  slug: denchcom-email-api
- baseURL: https://www.dench.com/api/v1
  baseurl_source: declared
  description: Environments operations.
  name: Dench Environments API
  slug: denchcom-environments-api
- baseURL: https://www.dench.com/api/v1
  baseurl_source: declared
  description: Files operations.
  name: Dench Files API
  slug: denchcom-files-api
- baseURL: https://www.dench.com/api/v1
  baseurl_source: declared
  description: Gateway operations.
  name: Dench Gateway API
  slug: denchcom-gateway-api
- baseURL: https://www.dench.com/api/v2
  baseurl_source: declared
  description: Inbox operations.
  name: Dench Inbox API
  slug: denchcom-inbox-api
- baseURL: https://www.dench.com/api/v2
  baseurl_source: declared
  description: Leads operations.
  name: Dench Leads API
  slug: denchcom-leads-api
- baseURL: https://www.dench.com/api/v1
  baseurl_source: declared
  description: Local operations.
  name: Dench Local API
  slug: denchcom-local-api
- baseURL: https://www.dench.com/api/v1
  baseurl_source: declared
  description: Members operations.
  name: Dench Members API
  slug: denchcom-members-api
- baseURL: https://www.dench.com/api/v1
  baseurl_source: declared
  description: Memory operations.
  name: Dench Memory API
  slug: denchcom-memory-api
- baseURL: https://www.dench.com/api/v1
  baseurl_source: declared
  description: Meta operations.
  name: Dench Meta API
  slug: denchcom-meta-api
- baseURL: https://www.dench.com/api/v2
  baseurl_source: declared
  description: Navigation operations.
  name: Dench Navigation API
  slug: denchcom-navigation-api
- baseURL: https://www.dench.com/api/v2
  baseurl_source: declared
  description: Opportunities operations.
  name: Dench Opportunities API
  slug: denchcom-opportunities-api
- baseURL: https://www.dench.com/api/v2
  baseurl_source: declared
  description: Outreach accounts operations.
  name: Dench Outreach Accounts API
  slug: denchcom-outreachaccounts-api
- baseURL: https://www.dench.com/api/v2
  baseurl_source: declared
  description: Revenue operations.
  name: Dench Revenue API
  slug: denchcom-revenue-api
- baseURL: https://www.dench.com/api/v1
  baseurl_source: declared
  description: Routines operations.
  name: Dench Routines API
  slug: denchcom-routines-api
- baseURL: https://www.dench.com/api/v2
  baseurl_source: declared
  description: Search operations.
  name: Dench Search API
  slug: denchcom-search-api
- baseURL: https://www.dench.com/api/v2
  baseurl_source: declared
  description: Signals operations.
  name: Dench Signals API
  slug: denchcom-signals-api
- baseURL: https://www.dench.com/api/v2
  baseurl_source: declared
  description: Sources operations.
  name: Dench Sources API
  slug: denchcom-sources-api
- baseURL: https://www.dench.com/api/v2
  baseurl_source: declared
  description: Tasks operations.
  name: Dench Tasks API
  slug: denchcom-tasks-api
- baseURL: https://www.dench.com/api/v2
  baseurl_source: declared
  description: Templates operations.
  name: Dench Templates API
  slug: denchcom-templates-api
- baseURL: https://www.dench.com/api/v2
  baseurl_source: declared
  description: Timeline operations.
  name: Dench Timeline API
  slug: denchcom-timeline-api
- baseURL: https://www.dench.com/api/v2
  baseurl_source: declared
  description: Usage operations.
  name: Dench Usage API
  slug: denchcom-usage-api
- baseURL: https://www.dench.com/api/v2
  baseurl_source: declared
  description: Views operations.
  name: Dench Views API
  slug: denchcom-views-api
- baseURL: https://www.dench.com/api/v2
  baseurl_source: declared
  description: Apps operations.
  name: Dench Apps API
  slug: denchcom-apps-api
- baseURL: https://www.dench.com/api/v2
  baseurl_source: declared
  description: Campaigns operations.
  name: Dench Campaigns API
  slug: denchcom-campaigns-api
- baseURL: https://www.dench.com/api/v2
  baseurl_source: declared
  description: Chat operations.
  name: Dench Chat API
  slug: denchcom-chat-api
- baseURL: https://www.dench.com/api/v2
  baseurl_source: declared
  description: Crm operations.
  name: Dench CRM API
  slug: denchcom-crm-api
- baseURL: https://www.dench.com/api/v1
  baseurl_source: declared
  description: Lists operations.
  name: Dench Lists API
  slug: denchcom-lists-api
- baseURL: https://www.dench.com/api/v1
  baseurl_source: declared
  description: Meetings operations.
  name: Dench Meetings API
  slug: denchcom-meetings-api
- baseURL: https://www.dench.com/api/v1
  baseurl_source: declared
  description: Notifications operations.
  name: Dench Notifications API
  slug: denchcom-notifications-api
- baseURL: https://www.dench.com/api/v1
  baseurl_source: declared
  description: Secrets operations.
  name: Dench Secrets API
  slug: denchcom-secrets-api
- baseURL: https://www.dench.com/api/v1
  baseurl_source: declared
  description: Settings operations.
  name: Dench Settings API
  slug: denchcom-settings-api
- baseURL: https://www.dench.com/api/v1
  baseurl_source: declared
  description: Workspace operations.
  name: Dench Workspace API
  slug: denchcom-workspace-api
artifact_total: 56
common:
- group: agent
  href: https://artifacts.apis.io/denchcom/agentic-access/denchcom-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/denchcom-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/denchcom/rate-limits/denchcom-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/denchcom-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/denchcom/plans/denchcom-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/denchcom-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/denchcom/rules/denchcom-rules.yml
  title: ''
  type: Spectral
  url: rules/denchcom-rules.yml
- group: design
  href: https://artifacts.apis.io/denchcom/json-ld/denchcom-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/denchcom-context.jsonld
- group: design
  href: https://artifacts.apis.io/denchcom/vocabulary/denchcom-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/denchcom-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/denchcom/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/denchcom/data-model/denchcom-data-model.yml
  title: ''
  type: DataModel
  url: data-model/denchcom-data-model.yml
- group: build
  href: https://artifacts.apis.io/denchcom/cli/denchcom-cli.yml
  title: ''
  type: CLI
  url: cli/denchcom-cli.yml
- group: design
  href: https://artifacts.apis.io/denchcom/conventions/denchcom-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/denchcom-conventions.yml
- group: design
  href: https://artifacts.apis.io/denchcom/conventions/denchcom-conventions.yml
  title: ''
  type: Conventions
  url: conventions/denchcom-conventions.yml
- group: auth
  href: https://artifacts.apis.io/denchcom/scopes/denchcom-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/denchcom-scopes.yml
- group: operate
  href: https://artifacts.apis.io/denchcom/lifecycle/denchcom-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/denchcom-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/denchcom/lifecycle/denchcom-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/denchcom-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/denchcom/errors/denchcom-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/denchcom-error-codes.yml
- group: design
  href: https://artifacts.apis.io/denchcom/errors/denchcom-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/denchcom-problem-types.yml
- group: design
  href: https://artifacts.apis.io/denchcom/conformance/denchcom-conformance.yml
  title: ''
  type: Conformance
  url: conformance/denchcom-conformance.yml
- group: other
  href: https://artifacts.apis.io/denchcom/overlays/denchcom-v1-mcp-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/denchcom-v1-mcp-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/denchcom/llms/denchcom-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/denchcom-llms.txt
- group: build
  href: https://artifacts.apis.io/denchcom/mcp/denchcom-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/denchcom-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/denchcom/mcp/denchcom-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/denchcom-mcp.yml
- group: agent
  href: https://artifacts.apis.io/denchcom/well-known/denchcom-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/denchcom-well-known.yml
- group: other
  href: https://artifacts.apis.io/denchcom/hosts/denchcom-hosts.yml
  title: ''
  type: Hosts
  url: hosts/denchcom-hosts.yml
- group: build
  href: https://artifacts.apis.io/denchcom/integrations/denchcom-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/denchcom-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/denchcom/vendors/denchcom-vendors.yml
  title: ''
  type: Vendors
  url: vendors/denchcom-vendors.yml
- group: build
  href: https://artifacts.apis.io/denchcom/packages/denchcom-packages.yml
  title: ''
  type: SDKs
  url: packages/denchcom-packages.yml
- group: build
  href: https://artifacts.apis.io/denchcom/packages/denchcom-packages.yml
  title: ''
  type: Packages
  url: packages/denchcom-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.dench.com/times/category/trust
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.dench.com/times/category/developers
- group: auth
  href: https://artifacts.apis.io/denchcom/authentication/denchcom-authentication.yml
  title: ''
  type: Authentication
  url: authentication/denchcom-authentication.yml
- group: auth
  href: https://artifacts.apis.io/denchcom/security/denchcom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/denchcom-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dench.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.dench.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.dench.com/docs/api/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://www.dench.com/docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://www.dench.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/DenchHQ
- group: commercial
  title: ''
  type: Pricing
  url: https://www.dench.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dench.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dench.com/privacy
- group: auth
  title: ''
  type: Security
  url: https://www.dench.com/security
- group: build
  title: ''
  type: Integrations
  url: https://www.dench.com/integrations
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/PDFXNVQj9n
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/denchhq
- group: other
  title: ''
  type: X
  url: https://x.com/DenchHQ
- group: other
  title: ''
  type: YCombinator
  url: https://www.ycombinator.com/companies/dench-com
created: '2026-12-15'
description: Dench (Dench HQ, Inc., San Francisco; Y Combinator-backed, listed by YC as Dench.com) builds an AI Revenue Engine and CRM for teams and agents that finds leads, runs outreach and manages accounts autonomously, positioned as a replacement for legacy CRM systems and GTM tools. Developers and AI agents work with a Dench workspace through an HTTP API, an MCP server, the dench CLI and an agent skill, with documentation hosted on Mintlify at dench.com/docs.
image: https://www.dench.com/og/home.png
json_schemas:
- name: Page
  property_count: 3
  slug: denchcom-page
jsonld:
- class_count: 4
  name: Denchcom Context
  property_count: 12
  slug: denchcom-context
layout: provider
mcp_servers:
- description: 'Dench documents two hosted (remote, streamable HTTP) MCP servers for its workspace: the MCP connector at https://mcp.dench.com/mcp (hand-named tools mirroring the Dench CLI) and MCP v2 at https://www.'
  name: Dench MCP servers
  slug: dench-mcp-servers
modified: '2026-12-15'
name: Dench
nav: Providers
network: true
overview: 'Dench publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 41 APIs, including Accounts API, Agent Config API, Auth API, and 38 more. Tagged areas include Company, CRM, Sales, Artificial Intelligence, and AI Agents.


  The Dench catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Dench''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 39 more developer resources.'
plans:
- name: Dench Plans Pricing
  plan_count: 4
  slug: denchcom-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 3
  name: Dench Rate Limits
  slug: denchcom-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Dench API Rules
  rule_count: 57
  severity_counts:
    error: 46
    hint: 0
    info: 2
    warn: 9
  slug: denchcom-rules
scopes:
- name: Dench Scopes
  scope_count: 5
  slug: denchcom-scopes
  summary_line: 5 scopes
score:
  band: exemplar
  composite: 74.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.69
      facet: regulatory
      mean: 15.1
      score: 39.7
      weight: 0.15
    - against: peer mean
      contribution: 9.29
      facet: upsert
      mean: 7.06
      score: 100.0
      weight: 0.1
    base: 61.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 74.77
  coverage:
    artifact_dirs: 29
    catalog_earned: 80.2
    catalog_earned_first_party: 24.0
    catalog_gap: 34.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 18.8
  facets:
    access_clarity: 57.4
    contract_governance: 35.6
    contract_quality: 69.1
    developer_ergonomics: 73.8
    discoverability: 75.0
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 39.0
      total: 41
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 100.0
security:
- kind: authentication
  name: Dench Authentication
  slug: denchcom-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: Dench Domain Security
  slug: denchcom-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: dench
  slug: denchcom-dench-provider-skill
  url: https://artifacts.apis.io/denchcom/skills/denchcom-dench-provider-skill.md
- name: denchcom-manage-an-account
  slug: denchcom-manage-an-account
  url: https://artifacts.apis.io/denchcom/skills/denchcom-manage-an-account.md
- name: denchcom-orient-in-a-workspace
  slug: denchcom-orient-in-a-workspace
  url: https://artifacts.apis.io/denchcom/skills/denchcom-orient-in-a-workspace.md
- name: denchcom-review-and-control-a-campaign
  slug: denchcom-review-and-control-a-campaign
  url: https://artifacts.apis.io/denchcom/skills/denchcom-review-and-control-a-campaign.md
- name: denchcom-work-tasks
  slug: denchcom-work-tasks
  url: https://artifacts.apis.io/denchcom/skills/denchcom-work-tasks.md
slug: denchcom
tags:
- Company
- CRM
- Sales
- Artificial Intelligence
- AI Agents
- Go-To-Market
- Outreach
- MCP
website: https://www.dench.com/
---
