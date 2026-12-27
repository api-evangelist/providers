---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 34
  human_in_the_loop: 3
  name: Attune Agentic Access
  operation_count: 54
  slug: attune-agentic-access
  summary_line: 54 operations · 34 acting · 3 human-in-the-loop
api_count: 2
apis:
- baseURL: https://tidegate.attune.inc
  baseurl_source: declared
  description: The account API from Attune, for account.
  name: Attune Account API
  slug: attune-account-api
- baseURL: https://tidegate.attune.inc
  baseurl_source: declared
  description: The system API from Attune, for system.
  name: Attune System API
  slug: attune-system-api
- baseURL: https://tidegate.attune.inc
  baseurl_source: declared
  description: The tenant API from Attune, for tenant.
  name: Attune Tenant API
  slug: attune-tenant-api
artifact_total: 21
common:
- group: agent
  href: https://artifacts.apis.io/attune/agentic-access/attune-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/attune-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/attune/rate-limits/attune-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/attune-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/attune/plans/attune-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/attune-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/attune/rules/attune-rules.yml
  title: ''
  type: Spectral
  url: rules/attune-rules.yml
- group: design
  href: https://artifacts.apis.io/attune/json-ld/attune-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/attune-context.jsonld
- group: design
  href: https://artifacts.apis.io/attune/vocabulary/attune-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/attune-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/attune/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/attune/data-model/attune-data-model.yml
  title: ''
  type: DataModel
  url: data-model/attune-data-model.yml
- group: operate
  href: https://artifacts.apis.io/attune/changelog/attune-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/attune-changelog.yml
- group: design
  href: https://artifacts.apis.io/attune/conventions/attune-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/attune-conventions.yml
- group: design
  href: https://artifacts.apis.io/attune/conventions/attune-conventions.yml
  title: ''
  type: Conventions
  url: conventions/attune-conventions.yml
- group: operate
  href: https://artifacts.apis.io/attune/lifecycle/attune-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/attune-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/attune/lifecycle/attune-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/attune-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/attune/errors/attune-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/attune-problem-types.yml
- group: design
  href: https://artifacts.apis.io/attune/conformance/attune-conformance.yml
  title: ''
  type: Conformance
  url: conformance/attune-conformance.yml
- group: other
  href: https://artifacts.apis.io/attune/overlays/attune-tidegate-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/attune-tidegate-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/attune/llms/attune-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/attune-llms.txt
- group: build
  href: https://artifacts.apis.io/attune/mcp/attune-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/attune-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/attune/mcp/attune-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/attune-mcp.yml
- group: agent
  href: https://artifacts.apis.io/attune/well-known/attune-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/attune-well-known.yml
- group: other
  href: https://artifacts.apis.io/attune/hosts/attune-hosts.yml
  title: ''
  type: Hosts
  url: hosts/attune-hosts.yml
- group: build
  href: https://artifacts.apis.io/attune/integrations/attune-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/attune-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/attune/vendors/attune-vendors.yml
  title: ''
  type: Vendors
  url: vendors/attune-vendors.yml
- group: build
  href: https://artifacts.apis.io/attune/packages/attune-packages.yml
  title: ''
  type: SDKs
  url: packages/attune-packages.yml
- group: build
  href: https://artifacts.apis.io/attune/packages/attune-packages.yml
  title: ''
  type: Packages
  url: packages/attune-packages.yml
- group: auth
  href: https://artifacts.apis.io/attune/authentication/attune-authentication.yml
  title: ''
  type: Authentication
  url: authentication/attune-authentication.yml
- group: auth
  href: https://artifacts.apis.io/attune/security/attune-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/attune-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://attune.inc/
- group: docs
  title: ''
  type: Documentation
  url: https://attune.inc/tidegate/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://attune.inc/tidegate/docs/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://attune.inc/tidegate/docs/plans
- group: start
  title: ''
  type: Portal
  url: https://tidegate.attune.inc/
- group: company
  title: ''
  type: Blog
  url: https://attune.inc/blog
- group: operate
  title: ''
  type: Support
  url: https://attune.inc/contact
- group: operate
  title: ''
  type: Community
  url: https://github.com/attunehq/tidegate/discussions
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/attunehq
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/attunehq/tidegate
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tidegate.attune.inc/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tidegate.attune.inc/privacy
created: '2026-12-09'
description: Attune (Attune Technologies, Inc., San Francisco, California) is a Y Combinator-backed applied AI company reimagining how people buy, sell, and rent homes. Instead of selling AI to real estate incumbents it starts and runs its own AI-native businesses, beginning with Beluga Real Estate, a residential brokerage coming soon in California. It also shares tools it builds for itself, including Tidegate, a service that enforces budgets and audits usage-based spend on every call to usage-priced APIs (hosted at tidegate.attune.inc or self-hosted from its open-source repository), and Otto, AI-native real estate transaction coordination.
image: https://attune.inc/img/tidegate/og.png
json_schemas:
- name: AuthorizationRequest
  property_count: 7
  slug: attune-authorization-request
- name: BudgetState
  property_count: 7
  slug: attune-budget-state
- name: EffectivePrice
  property_count: 6
  slug: attune-effective-price
- name: GitHubConnection
  property_count: 10
  slug: attune-git-hub-connection
- name: NewBudget
  property_count: 0
  slug: attune-new-budget
- name: SlackChannel
  property_count: 8
  slug: attune-slack-channel
jsonld:
- class_count: 120
  name: Attune Context
  property_count: 117
  slug: attune-context
layout: provider
mcp_servers:
- description: Attune's official remote MCP server for Tidegate. Lets coding agents inspect budgets and spend and (for admins) manage apps, meters, prices, budgets, alerts and API keys. Members get read-only access.
  name: Tidegate MCP Server
  slug: tidegate-mcp-server
modified: '2026-12-09'
name: Attune
nav: Providers
network: true
overview: 'Attune publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Account API, System API, and Tenant API. Tagged areas include Company, Artificial Intelligence, Real Estate, API Spend Management, and Usage-Based Billing.


  The Attune catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Attune''s developer surface includes changelog, authentication, documentation, getting-started guide, pricing, developer portal, engineering blog, and 32 more developer resources.'
plans:
- name: Attune Plans Pricing
  plan_count: 3
  slug: attune-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 2
  name: Attune Rate Limits
  slug: attune-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Attune API Rules
  rule_count: 48
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 12
  slug: attune-rules
score:
  band: strong
  composite: 57.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.19
      facet: regulatory
      mean: 15.1
      score: 16.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.95
  coverage:
    artifact_dirs: 27
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 72.3
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Attune Authentication
  slug: attune-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: Attune Domain Security
  slug: attune-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 4
skills:
- name: report-spend
  slug: attune-report-spend
  url: https://artifacts.apis.io/attune/skills/attune-report-spend.md
- name: reserve-and-settle-spend
  slug: attune-reserve-and-settle-spend
  url: https://artifacts.apis.io/attune/skills/attune-reserve-and-settle-spend.md
- name: rotate-an-api-key
  slug: attune-rotate-an-api-key
  url: https://artifacts.apis.io/attune/skills/attune-rotate-an-api-key.md
- name: set-up-a-budget
  slug: attune-set-up-a-budget
  url: https://artifacts.apis.io/attune/skills/attune-set-up-a-budget.md
slug: attune
tags:
- Company
- Artificial Intelligence
- Real Estate
- API Spend Management
- Usage-Based Billing
- Budgets
- Open Source
website: https://attune.inc/
---
