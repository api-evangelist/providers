---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: na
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 70.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Outfame Agentic Access
  operation_count: 6
  slug: outfame-com-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- description: Stateless remote MCP server over Streamable HTTP that needs no account or key; its read-only tools list plans, list free tools, search the blog, return company facts and return the signup link. A sepa
  name: Outfame MCP Server
  slug: outfame-mcp-server
- description: A2A JSON-RPC agent, Outfame Assistant, that answers questions about Outfame's plans and first-month prices, free tools, blog articles and how to get started; read-only and with no sign-in.
  name: Outfame A2A Agent
  slug: outfame-a2a-agent
- baseURL: https://www.outfame.com
  baseurl_source: declared
  description: The Agents API from Outfame, for agents.
  name: Outfame Agents API
  slug: outfame-com-agents-api
artifact_total: 20
asyncapis:
- description: ''
  name: Outfame Com Webhooks
  slug: outfame-com-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/outfame-com/well-known/outfame-com-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/outfame-com-support-security.txt
- group: agent
  href: https://artifacts.apis.io/outfame-com/agentic-access/outfame-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/outfame-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/outfame-com/rate-limits/outfame-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/outfame-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/outfame-com/plans/outfame-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/outfame-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/outfame-com/rules/outfame-com-rules.yml
  title: ''
  type: Spectral
  url: rules/outfame-com-rules.yml
- group: design
  href: https://artifacts.apis.io/outfame-com/json-ld/outfame-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/outfame-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/outfame-com/vocabulary/outfame-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/outfame-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/outfame-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/outfame-com/asyncapi/outfame-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/outfame-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/outfame-com/data-model/outfame-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/outfame-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/outfame-com/changelog/outfame-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/outfame-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/outfame-com/conventions/outfame-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/outfame-com-conventions.yml
- group: operate
  href: https://artifacts.apis.io/outfame-com/lifecycle/outfame-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/outfame-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/outfame-com/lifecycle/outfame-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/outfame-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/outfame-com/errors/outfame-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/outfame-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/outfame-com/conformance/outfame-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/outfame-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/outfame-com/llms/outfame-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/outfame-com-llms.txt
- group: other
  href: https://artifacts.apis.io/outfame-com/a2a/outfame-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/outfame-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/outfame-com/mcp/outfame-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/outfame-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/outfame-com/mcp/outfame-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/outfame-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/outfame-com/well-known/outfame-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/outfame-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/outfame-com/hosts/outfame-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/outfame-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/outfame-com/vendors/outfame-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/outfame-com-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://www.outfame.com/docs/agents/rest-api
- group: auth
  href: https://artifacts.apis.io/outfame-com/scopes/outfame-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/outfame-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/outfame-com/authentication/outfame-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/outfame-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/outfame-com/security/outfame-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/outfame-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.outfame.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.outfame.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.outfame.com/docs/quick-start
- group: company
  title: ''
  type: Blog
  url: https://www.outfame.com/blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.outfame.com/newsroom
- group: commercial
  title: ''
  type: Pricing
  url: https://www.outfame.com/pricing
- group: start
  title: ''
  type: Login
  url: https://www.outfame.com/login
- group: start
  title: ''
  type: SignUp
  url: https://www.outfame.com/setup
- group: operate
  title: ''
  type: Support
  url: https://support.outfame.com/en/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.outfame.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.outfame.com/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.outfame.com/docs/resources/changelog
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.outfame.com/privacy
created: '2026-12-23'
description: Outfame is an Instagram growth service, with TikTok support, that grows a customer's account by engaging the followers of accounts and hashtags the customer chooses, sold on monthly Go, Grow and Glory plans. For AI agents and developers it publishes a read-only public agent REST API under www.outfame.com/api/agents/v1 with an OpenAPI 3.1 contract, a no-auth remote MCP server and an A2A agent answering questions about plans, free tools and the blog, plus an OAuth 2.1 / auth.md-protected account API and account MCP server that let an agent read a user's own account summary with their approval. Its docs also describe a customer REST API at api.outfame.com/v1 (accounts, analytics, targeting, engagement, webhooks) and Node.js, Python and PHP SDKs; on 2026-12-23 that host did not resolve in DNS and none of the SDK packages existed on npm, PyPI or Packagist.
image: https://www.outfame.com/api/images/og
json_schemas:
- name: AccountSummary
  property_count: 5
  slug: outfame-com-account-summary
- name: BlogSearch
  property_count: 3
  slug: outfame-com-blog-search
- name: FreeTools
  property_count: 1
  slug: outfame-com-free-tools
- name: Plans
  property_count: 3
  slug: outfame-com-plans
jsonld:
- class_count: 10
  name: Outfame Com Context
  property_count: 40
  slug: outfame-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.outfame.com.
  name: Outfame MCP servers
  slug: outfame-mcp-servers
modified: '2026-12-23'
name: Outfame
nav: Providers
network: true
overview: 'Outfame publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Agents API, and 2 more. Tagged areas include Company, Instagram, TikTok, Social Media Marketing, and Growth Marketing.


  The Outfame catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Outfame''s developer surface includes changelog, API reference, authentication, documentation, getting-started guide, engineering blog, pricing, and 33 more developer resources.'
plans:
- name: Outfame Plans Pricing
  plan_count: 3
  slug: outfame-com-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 1
  name: Outfame Rate Limits
  slug: outfame-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Outfame API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: outfame-com-rules
scopes:
- name: Outfame Scopes
  scope_count: 1
  slug: outfame-com-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: strong
  composite: 64.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.83
      facet: regulatory
      mean: 15.1
      score: 40.6
      weight: 0.15
    base: 60.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.36
  coverage:
    artifact_dirs: 29
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 79.2
    developer_ergonomics: 48.3
    discoverability: 86.7
    operational_transparency: 57.1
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
    score: 40.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Outfame Authentication
  slug: outfame-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Outfame Domain Security
  slug: outfame-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: outfame-compare-plans
  slug: outfame-com-compare-plans
  url: https://artifacts.apis.io/outfame-com/skills/outfame-com-compare-plans.md
- name: outfame-read-account-summary
  slug: outfame-com-read-account-summary
  url: https://artifacts.apis.io/outfame-com/skills/outfame-com-read-account-summary.md
- name: outfame-search-blog
  slug: outfame-com-search-blog
  url: https://artifacts.apis.io/outfame-com/skills/outfame-com-search-blog.md
slug: outfame-com
tags:
- Company
- Instagram
- TikTok
- Social Media Marketing
- Growth Marketing
- Influencer Marketing
- MCP
- A2A
- AI Agents
website: https://www.outfame.com/
---
