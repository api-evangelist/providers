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
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: na
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.6
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: A Prometheus-compatible read API for querying Embrace metrics with PromQL. Standard Embrace metrics and any Custom Metrics an organization has created are queryable across one app, several apps, or ev
  name: Embrace Metrics API
  slug: embrace-metrics-api
- description: A REST management API for creating, retrieving and deleting the custom metrics of an Embrace organization. A custom metric is defined from a base Embrace metric plus group_by dimensions, a filter tree
  name: Embrace Custom Metrics API
  slug: embrace-custom-metrics-api
- description: A hosted Model Context Protocol server over Streamable HTTP that exposes an Embrace organization's real-user observability data to MCP-capable AI assistants. Twenty-one published tools span apps, cras
  name: Embrace MCP Server
  slug: embrace-mcp-server
artifact_total: 16
asyncapis:
- description: ''
  name: Embrace Alerts Webhooks
  slug: embrace-alerts-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/embrace/security/embrace-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/embrace-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/embrace/security/embrace-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/embrace-vulnerability-disclosure.yml
- group: company
  title: ''
  type: Website
  url: https://embrace.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://embrace.io/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://embrace.io/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://embrace.io/docs/metrics-forwarding/metrics-api/
- group: start
  title: ''
  type: GettingStarted
  url: https://embrace.io/docs/ios/6x/getting-started/
- group: operate
  title: ''
  type: Support
  url: https://embraceio-community.slack.com/join/shared_invite/zt-46iaieyz5-_684dnJ8U1yspqeQf~AGJA
- group: company
  title: ''
  type: Blog
  url: https://embrace.io/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://embrace.io/feed/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/embrace-io
- group: commercial
  title: ''
  type: Pricing
  url: https://embrace.io/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://dash.embrace.io/signup
- group: start
  title: ''
  type: Login
  url: https://dash.embrace.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://embrace.io/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://embrace.io/privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.embrace.io/
- group: operate
  title: ''
  type: ChangeLog
  url: https://embrace.io/docs/product/changelog/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.embrace.io/
- group: build
  href: https://artifacts.apis.io/embrace/packages/embrace-packages.yml
  title: ''
  type: Packages
  url: packages/embrace-packages.yml
- group: build
  href: https://artifacts.apis.io/embrace/packages/embrace-packages.yml
  title: ''
  type: SDKs
  url: packages/embrace-packages.yml
- group: build
  href: https://artifacts.apis.io/embrace/cli/embrace-cli.yml
  title: ''
  type: CLI
  url: cli/embrace-cli.yml
- group: agent
  href: https://artifacts.apis.io/embrace/well-known/embrace-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/embrace-well-known.yml
- group: agent
  href: https://artifacts.apis.io/embrace/mcp/embrace-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/embrace-mcp.yml
- group: agent
  href: https://artifacts.apis.io/embrace/llms/embrace-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/embrace-llms.txt
- group: auth
  href: https://artifacts.apis.io/embrace/authentication/embrace-authentication.yml
  title: ''
  type: Authentication
  url: authentication/embrace-authentication.yml
- group: auth
  href: https://artifacts.apis.io/embrace/scopes/embrace-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/embrace-scopes.yml
- group: design
  href: https://artifacts.apis.io/embrace/conventions/embrace-conventions.yml
  title: ''
  type: Conventions
  url: conventions/embrace-conventions.yml
- group: design
  href: https://artifacts.apis.io/embrace/errors/embrace-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/embrace-problem-types.yml
- group: design
  href: https://artifacts.apis.io/embrace/lifecycle/embrace-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/embrace-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/embrace/conformance/embrace-conformance.yml
  title: ''
  type: Conformance
  url: conformance/embrace-conformance.yml
- group: design
  href: https://artifacts.apis.io/embrace/asyncapi/embrace-alerts-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/embrace-alerts-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/embrace/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/embrace/plans/embrace-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/embrace-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/embrace/rate-limits/embrace-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/embrace-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/embrace/privacy/embrace-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/embrace-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/embrace-io/cortex-xcor-rum-claude-plugin
created: '2026-08-12'
description: Embrace is a user-focused observability platform for mobile and web applications, built on OpenTelemetry. Its SDKs for iOS, Android, React Native, Flutter, Unity and the browser capture full-fidelity session, crash, exception, log, trace and network telemetry from real users, and the platform turns that into crash-free rates, user journeys, synthetics and custom dashboards. For programmatic access Embrace publishes a Prometheus-compatible Metrics API queried with PromQL, a Custom Metrics API for creating and managing derived metrics, OTLP forwarding to third-party destinations such as Datadog, Grafana Cloud, New Relic, Honeycomb, Elastic, Splunk, Chronosphere and Observe, outgoing alert webhooks, and a hosted Model Context Protocol server that exposes 21 read tools over crash, exception, log, span, session and network data to AI assistants using OAuth 2.0 or service-account bearer tokens.
finops:
- has_sources: true
  method: derived
  name: Embrace Finops
  primary_unit: sessions
  service_category: ''
  slug: embrace-finops
  template: false
image: https://embrace.io/wp-content/uploads/2023/07/Embrace-Logo-Pref-Lead-on-Yellow_1200x627.png
layout: provider
mcp_servers:
- description: The Embrace MCP server exposes an organization's real-user mobile and web observability data — apps, crashes, exceptions, logs, sessions, spans and network endpoints — to MCP-capable AI assistants. Sh
  name: Embrace MCP Server
  slug: embrace
modified: '2026-08-12'
name: Embrace
nav: Providers
network: true
overview: 'Embrace is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Observability, Monitoring, Mobile, and Real User Monitoring.


  The Embrace catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Embrace''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 30 more developer resources.'
plans:
- name: Embrace Plans Pricing
  plan_count: 3
  slug: embrace-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 14
  name: Embrace Rate Limits
  slug: embrace-rate-limits
scopes:
- name: Embrace Scopes
  scope_count: 3
  slug: embrace-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: strong
  composite: 64.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    base: 60.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.82
  coverage:
    artifact_dirs: 29
    catalog_earned: 67.0
    catalog_earned_first_party: 24.0
    catalog_gap: 48.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 18.2
    contract_quality: 45.3
    developer_ergonomics: 73.8
    discoverability: 73.3
    operational_transparency: 83.3
  previous_composite: 64.8
  provenance:
    conformance: first-party
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/embrace/embrace-2026-08-17T080406.png
security:
- kind: authentication
  name: Embrace Authentication
  slug: embrace-authentication
  summary_line: http/oauth2 · 5 schemes
- kind: domain-security
  name: Embrace Domain Security
  slug: embrace-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Embrace Vulnerability Disclosure
  slug: embrace-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Embrace Trust Center
  slug: embrace-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: Embrace daily app health check
  slug: embrace-daily-app-health-check
  url: https://artifacts.apis.io/embrace/skills/embrace-daily-app-health-check.md
- name: Investigate an Embrace crash to root cause
  slug: embrace-investigate-crash
  url: https://artifacts.apis.io/embrace/skills/embrace-investigate-crash.md
- name: Query the Embrace Metrics API with PromQL
  slug: embrace-query-metrics-promql
  url: https://artifacts.apis.io/embrace/skills/embrace-query-metrics-promql.md
slug: embrace
tags:
- Company
- Observability
- Monitoring
- Mobile
- Real User Monitoring
- OpenTelemetry
- Metrics
- Crash Reporting
- Application Performance Monitoring
- Developer Tools
- MCP
website: https://embrace.io/
---
