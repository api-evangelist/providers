---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Nango Agentic Access
  operation_count: 21
  slug: nango-agentic-access
  summary_line: 21 operations · 14 acting
api_count: 1
apis:
- description: Nango provides a unified API platform for building product integrations with 600+ external APIs. It offers managed API authentication (OAuth and other auth methods), a syncing framework, proxy for API
  name: Nango
  slug: nango
- baseURL: https://api.nango.dev
  baseurl_source: spec
  description: Trigger one-shot actions.
  name: Nango Actions API
  phrasing_intents:
  - id: triggerAction
    intent: Trigger an integration action
    question: How do I run an action defined in an integration?
  phrasing_ops: 1
  slug: nango-actions-api
- baseURL: https://api.nango.dev
  baseurl_source: spec
  description: Manage end-user connections and credentials.
  name: Nango Connections API
  phrasing_intents:
  - id: listConnections
    intent: List my connections
    question: Which connections have I set up in Nango?
  - id: importConnection
    intent: Import a connection
    question: How do I import a saved connection from another account?
  - id: getConnection
    intent: Get a connection and its credentials
    question: Where can I see the credentials stored for one connection?
  - id: patchConnection
    intent: Update a connection
    question: Can I edit an existing connection's settings?
  - id: deleteConnection
    intent: Delete a connection
    question: How do I remove a connection I no longer use?
  - id: setConnectionMetadata
    intent: Set metadata on a connection
    question: How do I attach metadata to a connection?
  - id: editConnectionMetadata
    intent: Edit metadata on a connection
    question: Can I change just one field of a connection's metadata?
  phrasing_ops: 7
  slug: nango-connections-api
- baseURL: https://api.nango.dev
  baseurl_source: spec
  description: Manage integration definitions.
  name: Nango Integrations API
  phrasing_intents:
  - id: listIntegrations
    intent: List integrations
    question: Which integrations are configured in my Nango account?
  - id: createIntegration
    intent: Create an integration
    question: How do I add a new integration for a connected account?
  - id: getIntegration
    intent: Get an integration
    question: What are the details of a specific integration?
  - id: updateIntegration
    intent: Update an integration
    question: Can I change the settings of an existing integration?
  - id: deleteIntegration
    intent: Delete an integration
    question: How do I remove an integration I no longer use?
  phrasing_ops: 5
  slug: nango-integrations-api
- baseURL: https://api.nango.dev
  baseurl_source: spec
  description: Proxy requests to upstream APIs with credential injection.
  name: Nango Proxy API
  phrasing_intents:
  - id: proxyGet
    intent: Proxy a GET request to an upstream API
    question: How do I fetch data from an upstream API through Nango?
  - id: proxyPost
    intent: Proxy a POST request to an upstream API
    question: How do I create a resource on an upstream API through Nango?
  - id: proxyPut
    intent: Proxy a PUT request to an upstream API
    question: How do I update a resource on an upstream API through Nango?
  - id: proxyPatch
    intent: Proxy a PATCH request through Nango
    question: Can I send a raw PATCH request to an upstream API through Nango?
  - id: proxyDelete
    intent: Proxy a DELETE request to an upstream API
    question: How do I delete a resource on an upstream API through Nango?
  phrasing_ops: 5
  slug: nango-proxy-api
- baseURL: https://api.nango.dev
  baseurl_source: spec
  description: Manage and trigger data syncs.
  name: Nango Syncs API
  phrasing_intents:
  - id: getSyncRecords
    intent: Get records from a sync
    question: How do I fetch the records a sync pulled for a connection?
  - id: triggerSync
    intent: Trigger a sync
    question: How do I kick off a sync for a connection?
  - id: getSyncStatus
    intent: Check a sync's status
    question: Is my sync still running or has it finished?
  phrasing_ops: 3
  slug: nango-syncs-api
artifact_total: 38
collections:
- collection_type: open
  name: Nango Actions API
  slug: open-nango-actions-api
- collection_type: open
  name: Nango Actions Connections API
  slug: open-nango-connections-api
- collection_type: open
  name: Nango Actions Integrations API
  slug: open-nango-integrations-api
- collection_type: open
  name: Nango Actions Proxy API
  slug: open-nango-proxy-api
- collection_type: open
  name: Nango Actions Syncs API
  slug: open-nango-syncs-api
- collection_type: open
  name: Nango API
  slug: open-nango
common:
- group: commercial
  href: https://artifacts.apis.io/nango/plans/nango-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nango-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nango/rate-limits/nango-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nango-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nango/finops/nango-finops.yml
  title: ''
  type: FinOps
  url: finops/nango-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.nango.dev/
- group: agent
  href: https://artifacts.apis.io/nango/agentic-access/nango-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nango-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/nango/security/nango-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nango-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nango/security/nango-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nango-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/nango/authentication/nango-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nango-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/nangohq
- group: docs
  title: ''
  type: Documentation
  url: https://nango.dev/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://nango.dev/docs/getting-started/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://nango.dev/pricing
- group: company
  title: ''
  type: Blog
  url: https://nango.dev/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://nango.dev/docs/updates
- group: operate
  title: ''
  type: StatusPage
  url: https://status.nango.dev/
- group: start
  title: ''
  type: Portal
  url: https://app.nango.dev
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nango.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nango.dev/privacy-policy
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/NangoHQ/nango
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://mcp.nango.dev/mcp
- group: docs
  title: MCP Documentation
  type: MCPDocumentation
  url: https://nango.dev/docs/reference/backend/management-mcp
- group: commercial
  href: https://artifacts.apis.io/nango/terms/nango-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nango-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nango/privacy/nango-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nango-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nango/eligibility/nango-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nango-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/nango/data-license/nango-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nango-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/nangohq/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/nangohq/nango
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/nangohq/function-builder
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/nangohq/ai-ide-prompts
created: '2026-01-02'
description: Nango.dev is a developer infrastructure platform that simplifies building product integrations with external APIs. It provides the infrastructure to build reliable, scalable integrations fast, including API authentication, a syncing framework, webhook handling, and observability, supporting over 400 APIs with 600+ pre-built integrations.
features:
- 'Free: 10 connections, 100k proxy/runs/logs/storage/webhooks, 2 envs'
- 'Starter from $50/mo: 20 connections, 200k usage, 3 envs'
- 'Growth from $500/mo: 100 connections, 1M usage, 10 envs, priority support'
- 'Enterprise custom: unlimited, SOC 2, RBAC, SAML SSO, HIPAA option'
- Self-hosting available on Enterprise
- 400+ pre-built API integrations
- 'Auth: OAuth 2.0/1.0a, API Key, Basic, JWT, custom'
- Proxy API for authenticated calls without token management
- Sync engine for incremental data syncs
- Actions for one-shot operations
- Webhooks bridging external -> your app
- Functions (TypeScript) for custom logic
- Connect UI for embedded auth flows
- Admin dashboard for connection health
- Logs and metrics for each integration
- Open-source core (MIT license)
finops:
- has_sources: true
  method: derived
  name: Nango Finops
  primary_unit: subscription
  service_category: ''
  slug: nango-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nango.png
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-09-06'
name: Nango
nav: Providers
network: true
overview: 'Nango publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Actions API, Connections API, Integrations API, and 3 more. Tagged areas include AI Agents, Integration, OAuth, Syncing, and Unified API.


  The Nango catalog on APIs.io includes 1 Spectral governance ruleset.


  Nango''s developer surface includes authentication, documentation, getting-started guide, pricing, engineering blog, changelog, developer portal, and 22 more developer resources.'
plans:
- name: Nango Plans Pricing
  plan_count: 4
  slug: nango-plans-pricing
- name: Nango Price Estimates
  plan_count: 0
  slug: nango-price-estimates
random_paper: 11
rate_limits:
- limit_count: 3
  name: Nango Rate Limits
  slug: nango-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Nango API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: nango-rules
score:
  band: strong
  composite: 55.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 15.1
      score: 26.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.02
  coverage:
    artifact_dirs: 27
    catalog_earned: 54.5
    catalog_earned_first_party: 12.0
    catalog_gap: 60.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 13.6
    contract_quality: 52.4
    developer_ergonomics: 57.4
    discoverability: 66.7
    operational_transparency: 54.8
  previous_composite: 55.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/nango/nango-2026-08-17T083516.png
security:
- kind: authentication
  name: Nango Authentication
  slug: nango-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Nango Domain Security
  slug: nango-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Nango Vulnerability Disclosure
  slug: nango-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: nango
tags:
- AI Agents
- Integration
- OAuth
- Syncing
- Unified API
- Webhook
- Authentication
website: https://www.nango.dev/
---
