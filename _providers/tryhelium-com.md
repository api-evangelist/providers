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
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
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
  score: 48.8
  scored_at: '2026-12-26'
api_count: 3
apis:
- baseURL: https://app.tryhelium.com/api
  baseurl_source: declared
  description: Run read-only ClickHouse SQL against an organization's Helium events, revenue, subscriptions and users (the customer_v1 schema) with a Data Access secret key as a bearer token. Private beta.
  name: Helium Data Access API
  slug: data-access-api
- description: 'Remote, OAuth-protected Model Context Protocol server that connects AI tools to a Helium organization to read paywalls, workflows, triggers, targeting, experiments and metrics, query Data Access, and '
  name: Helium MCP Server
  slug: mcp-server
- description: Public, no-login MCP server hosted on the Helium docs site for searching and reading the Helium documentation.
  name: Helium Docs MCP Server
  slug: docs-mcp-server
artifact_total: 18
common:
- group: operate
  href: https://artifacts.apis.io/tryhelium-com/rate-limits/tryhelium-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tryhelium-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tryhelium-com/plans/tryhelium-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tryhelium-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tryhelium-com/rules/tryhelium-com-rules.yml
  title: ''
  type: Spectral
  url: rules/tryhelium-com-rules.yml
- group: design
  href: https://artifacts.apis.io/tryhelium-com/json-ld/tryhelium-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tryhelium-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/tryhelium-com/vocabulary/tryhelium-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tryhelium-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tryhelium-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tryhelium-com/data-model/tryhelium-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tryhelium-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/tryhelium-com/changelog/tryhelium-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tryhelium-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/tryhelium-com/conventions/tryhelium-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tryhelium-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/tryhelium-com/sandbox/tryhelium-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/tryhelium-com-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.tryhelium.com
- group: auth
  href: https://artifacts.apis.io/tryhelium-com/security/tryhelium-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tryhelium-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tryhelium-com/authentication/tryhelium-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tryhelium-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tryhelium-com/scopes/tryhelium-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/tryhelium-com-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.tryhelium.com/data-access/changelog
- group: design
  href: https://artifacts.apis.io/tryhelium-com/lifecycle/tryhelium-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tryhelium-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tryhelium-com/errors/tryhelium-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tryhelium-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tryhelium-com/conformance/tryhelium-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tryhelium-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tryhelium-com/llms/tryhelium-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tryhelium-com-llms.txt
- group: other
  href: https://artifacts.apis.io/tryhelium-com/a2a/tryhelium-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/tryhelium-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/tryhelium-com/mcp/tryhelium-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/tryhelium-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/tryhelium-com/mcp/tryhelium-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tryhelium-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tryhelium-com/well-known/tryhelium-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tryhelium-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/tryhelium-com/hosts/tryhelium-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tryhelium-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/tryhelium-com/integrations/tryhelium-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/tryhelium-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/tryhelium-com/vendors/tryhelium-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tryhelium-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/tryhelium-com/packages/tryhelium-com-packages.yml
  title: ''
  type: SDKs
  url: packages/tryhelium-com-packages.yml
- group: build
  href: https://artifacts.apis.io/tryhelium-com/packages/tryhelium-com-packages.yml
  title: ''
  type: Packages
  url: packages/tryhelium-com-packages.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.tryhelium.com/
- group: auth
  href: https://artifacts.apis.io/tryhelium-com/security/tryhelium-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tryhelium-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tryhelium.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tryhelium.com/getting-started/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tryhelium.com/getting-started/quickstart
- group: company
  title: ''
  type: Blog
  url: https://tryhelium.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://tryhelium.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cloudcaptainai
- group: start
  title: ''
  type: SignUp
  url: https://auth.tryhelium.com/signup
- group: start
  title: ''
  type: Login
  url: https://auth.tryhelium.com/en/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tryhelium.com/support-pages/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tryhelium.com/support-pages/privacy-policy
- group: other
  title: ''
  type: Subprocessors
  url: https://tryhelium.com/support-pages/sub-processors
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.tryhelium.com/api/mcp
  - status: 200
    url: https://tryhelium.com
  reason: partner-login
  state: gated
created: '2026-12-24'
description: Helium (tryhelium.com) is a Y Combinator-backed remote paywall and app-monetization platform for iOS, Android, React Native and Flutter apps. Teams design and edit paywalls without app updates, run A/B tests, targeting and experiments, add Stripe or Paddle web checkout (App2Web), and track subscription revenue. Developers integrate through first-party mobile SDKs, a read-only SQL Data Access API over events, revenue, subscriptions and users, an OAuth-protected remote MCP server for dashboard data and paywall drafts, and a public docs MCP server.
image: https://framerusercontent.com/assets/pcH2IHbE0CWp5bIoqCuzG4fafA.png
json_schemas:
- name: PostApiMetricsQueryRequest
  property_count: 1
  slug: tryhelium-com-post-api-metrics-query-request
- name: PostApiMetricsQueryResponse
  property_count: 4
  slug: tryhelium-com-post-api-metrics-query-response
jsonld:
- class_count: 2
  name: Tryhelium Com Context
  property_count: 5
  slug: tryhelium-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at app.tryhelium.com requiring OAuth; 46 tools listed.
  name: Helium MCP Server
  slug: helium-mcp-server
modified: '2026-12-24'
name: Helium
nav: Providers
network: true
overview: 'Helium is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including Data Access API, and 2 more. Tagged areas include Company, Paywalls, Mobile App, Subscription, and A/B Testing.


  The Helium catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Helium''s developer surface includes changelog, sandbox, authentication, documentation, getting-started guide, engineering blog, pricing, and 34 more developer resources.'
plans:
- name: Helium Plans Pricing
  plan_count: 2
  slug: tryhelium-com-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 7
  name: Helium Rate Limits
  slug: tryhelium-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Helium API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: tryhelium-com-rules
scopes:
- name: Helium Scopes
  scope_count: 6
  slug: tryhelium-com-scopes
  summary_line: 6 scopes
score:
  band: developing
  composite: 53.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.51
      facet: regulatory
      mean: 15.1
      score: 38.5
      weight: 0.15
    base: 50.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.83
  coverage:
    artifact_dirs: 28
    catalog_earned: 79.8
    catalog_earned_first_party: 20.0
    catalog_gap: 35.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 66.9
    discoverability: 80.0
    operational_transparency: 54.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 38.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Helium Authentication
  slug: tryhelium-com-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Helium Domain Security
  slug: tryhelium-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Helium Trust Center
  slug: tryhelium-com-trust-center
  summary_line: SOC 2 Type I
skill_count: 4
skills:
- name: helium-data-access
  slug: tryhelium-com-helium-data-access-provider
  url: https://artifacts.apis.io/tryhelium-com/skills/tryhelium-com-helium-data-access-provider.md
- name: helium-diagnostics
  slug: tryhelium-com-helium-diagnostics-provider
  url: https://artifacts.apis.io/tryhelium-com/skills/tryhelium-com-helium-diagnostics-provider.md
- name: helium
  slug: tryhelium-com-helium-provider
  url: https://artifacts.apis.io/tryhelium-com/skills/tryhelium-com-helium-provider.md
- name: query-helium-data
  slug: tryhelium-com-query-helium-data
  url: https://artifacts.apis.io/tryhelium-com/skills/tryhelium-com-query-helium-data.md
slug: tryhelium-com
tags:
- Company
- Paywalls
- Mobile App
- Subscription
- A/B Testing
- App Monetization
- In-App Purchases
- MCP
- SDK
website: https://tryhelium.com
---
