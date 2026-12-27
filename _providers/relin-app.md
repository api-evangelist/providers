---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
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
    rate_limit_signal: false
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
- acting_count: 22
  human_in_the_loop: 3
  name: Relin Agentic Access
  operation_count: 45
  slug: relin-app-agentic-access
  summary_line: 45 operations · 22 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://relin.app
  baseurl_source: declared
  description: Manage alert channels.
  name: Relin Alerts API
  slug: relin-app-alerts-api
- baseURL: https://relin.app
  baseurl_source: declared
  description: Create and manage backend API keys.
  name: Relin API keys API
  slug: relin-app-api-keys-api
- baseURL: https://relin.app
  baseurl_source: declared
  description: Apps that send customer webhooks.
  name: Relin Dispatch apps API
  slug: relin-app-dispatch-apps-api
- baseURL: https://relin.app
  baseurl_source: declared
  description: Customer-managed webhook URLs.
  name: Relin Endpoints API
  slug: relin-app-endpoints-api
- baseURL: https://relin.app
  baseurl_source: declared
  description: Dispatch event types exposed in portals.
  name: Relin Event types API
  slug: relin-app-event-types-api
- baseURL: https://relin.app
  baseurl_source: declared
  description: Read sources, events, delivery attempts, and open issues.
  name: Relin Events API
  slug: relin-app-events-api
- baseURL: https://relin.app
  baseurl_source: declared
  description: Outbound webhook messages and replay.
  name: Relin Messages API
  slug: relin-app-messages-api
- baseURL: https://relin.app
  baseurl_source: declared
  description: Read workspace-level metrics.
  name: Relin Metrics API
  slug: relin-app-metrics-api
- baseURL: https://relin.app
  baseurl_source: declared
  description: Customers or accounts receiving webhooks.
  name: Relin Recipients API
  slug: relin-app-recipients-api
- baseURL: https://relin.app
  baseurl_source: declared
  description: Inspect and control retry jobs.
  name: Relin Retries API
  slug: relin-app-retries-api
- baseURL: https://relin.app
  baseurl_source: declared
  description: Current authenticated workspace context.
  name: Relin Workspace API
  slug: relin-app-workspace-api
artifact_total: 19
asyncapis:
- description: ''
  name: Relin App Webhooks
  slug: relin-app-webhooks
common:
- group: other
  href: https://artifacts.apis.io/relin-app/capabilities/relin-app-capability-edges.yml
  title: Relin Business Capability Map
  type: CapabilityMap
  url: capabilities/relin-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/relin-app/agentic-access/relin-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/relin-app-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/relin-app/rules/relin-app-rules.yml
  title: ''
  type: Spectral
  url: rules/relin-app-rules.yml
- group: design
  href: https://artifacts.apis.io/relin-app/json-ld/relin-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/relin-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/relin-app/vocabulary/relin-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/relin-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/relin-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/relin-app/asyncapi/relin-app-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/relin-app-webhooks.yml
- group: design
  href: https://artifacts.apis.io/relin-app/data-model/relin-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/relin-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/relin-app/conventions/relin-app-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/relin-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/relin-app/conventions/relin-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/relin-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/relin-app/errors/relin-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/relin-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/relin-app/conformance/relin-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/relin-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/relin-app/mcp/relin-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/relin-app-mcp.yml
- group: agent
  href: https://artifacts.apis.io/relin-app/well-known/relin-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/relin-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/relin-app/hosts/relin-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/relin-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/relin-app/vendors/relin-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/relin-app-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://relin.app/docs/ingest
- group: auth
  href: https://artifacts.apis.io/relin-app/authentication/relin-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/relin-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/relin-app/security/relin-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/relin-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/relin-app/security/relin-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/relin-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://relin.app/
- group: docs
  title: ''
  type: Documentation
  url: https://relin.app/docs
- group: start
  title: ''
  type: Login
  url: https://relin.app/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://relin.app/privacy
- group: auth
  title: ''
  type: Security
  url: https://relin.app/security
- group: start
  title: ''
  type: SignUp
  url: https://relin.app/login
- group: operate
  title: ''
  type: Support
  url: https://relin.app/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://relin.app/terms
created: '2026-11-22'
description: Relin provides webhook reliability infrastructure for teams that ship. It receives, delivers, and monitors webhooks from services like Stripe, Shopify, and GitHub, alerting users when events go missing. The platform offers inbound setup, vendor guides, dispatch building, and configurable alerts, aiming to ensure reliable webhook delivery and observability for modern applications.
jsonld:
- class_count: 1
  name: Relin App Context
  property_count: 3
  slug: relin-app-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.relin.app.
  name: Relin MCP Server
  slug: relin-app-mcp-yml
modified: '2026-11-22'
name: Relin
nav: Providers
network: true
overview: 'Relin publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Alerts API, API keys API, Dispatch apps API, and 8 more. Tagged areas include Webhook, Reliability, Monitoring, Integration, and Alerts.


  The Relin catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Relin''s developer surface includes getting-started guide, authentication, documentation, signup flow, support, and 23 more developer resources.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Relin API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: relin-app-rules
score:
  band: developing
  composite: 45.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 41.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.04
  coverage:
    artifact_dirs: 22
    catalog_earned: 40.8
    catalog_earned_first_party: 0.0
    catalog_gap: 74.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 62.4
    developer_ergonomics: 43.5
    discoverability: 66.7
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: Relin Authentication
  slug: relin-app-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Relin Domain Security
  slug: relin-app-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Relin Vulnerability Disclosure
  slug: relin-app-vulnerability-disclosure
  summary_line: no policy recorded
slug: relin-app
tags:
- Webhook
- Reliability
- Monitoring
- Integration
- Alerts
website: https://relin.app/
---
