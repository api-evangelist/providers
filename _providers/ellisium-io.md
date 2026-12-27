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
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Read-only remote MCP server (Streamable HTTP) that lets an AI agent read an agency's Ellisium Watch results - the sites it checks, current problems and when they started, per-site check status, day-by
  name: Ellisium Watch MCP Server
  slug: ellisium-watch-mcp
- baseURL: https://api.ellisium.io
  baseurl_source: declared
  description: REST endpoints for registering, listing, testing and removing the webhook addresses that Ellisium Watch posts to when a morning check finds something newly broken or newly fixed. Slack and Discord add
  name: Ellisium Watch Webhooks API
  slug: ellisium-watch-webhooks
artifact_total: 14
asyncapis:
- description: ''
  name: Ellisium Io Webhooks
  slug: ellisium-io-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/ellisium-io/rate-limits/ellisium-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ellisium-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ellisium-io/plans/ellisium-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ellisium-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ellisium-io/rules/ellisium-io-rules.yml
  title: ''
  type: Spectral
  url: rules/ellisium-io-rules.yml
- group: design
  href: https://artifacts.apis.io/ellisium-io/json-ld/ellisium-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ellisium-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/ellisium-io/vocabulary/ellisium-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ellisium-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ellisium-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ellisium-io/asyncapi/ellisium-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ellisium-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/ellisium-io/data-model/ellisium-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ellisium-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/ellisium-io/conventions/ellisium-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ellisium-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/ellisium-io/authentication/ellisium-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ellisium-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ellisium-io/scopes/ellisium-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ellisium-io-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://ellisium.io/terms
- group: design
  href: https://artifacts.apis.io/ellisium-io/lifecycle/ellisium-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ellisium-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ellisium-io/conformance/ellisium-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ellisium-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ellisium-io/llms/ellisium-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ellisium-io-llms.txt
- group: build
  href: https://artifacts.apis.io/ellisium-io/mcp/ellisium-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/ellisium-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/ellisium-io/mcp/ellisium-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ellisium-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ellisium-io/well-known/ellisium-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ellisium-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/ellisium-io/hosts/ellisium-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ellisium-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/ellisium-io/integrations/ellisium-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/ellisium-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ellisium-io/vendors/ellisium-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ellisium-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ellisium-io/security/ellisium-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ellisium-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ellisium.io/
- group: docs
  title: ''
  type: Documentation
  url: https://ellisium.io/guides
- group: start
  title: ''
  type: GettingStarted
  url: https://ellisium.io/guides/watch-for-ai-agents-and-team-chat
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ellisium.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ellisium.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://ellisium.io/privacy
created: '2026-12-24'
description: Ellisium Watch is an early-access service from Ellisium for web agencies that checks the contact forms, GA4/Meta/Google Ads tracking after cookie consent, key pages, old redirect addresses and AI-search crawler access on the client websites an agency looks after, every morning, emails alerts when something breaks or is fixed, and produces a monthly report per site. Agencies can read their results from AI agents through a read-only remote MCP server (OAuth or ew_ API key) and receive signed webhook events in Slack, Discord or their own tools. Ellisium also offers free website check tools and fixed-price one-time checks.
image: https://ellisium.io/og-image.png
json_schemas:
- name: PostApiWatchWebhooksRequest
  property_count: 1
  slug: ellisium-io-post-api-watch-webhooks-request
jsonld:
- class_count: 1
  name: Ellisium Io Context
  property_count: 1
  slug: ellisium-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.ellisium.io over streamable HTTP requiring OAuth; 5 tools listed.
  name: Ellisium Watch
  slug: ellisium-watch
modified: '2026-12-25'
name: Ellisium Watch
nav: Providers
network: true
overview: 'Ellisium Watch is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Webhooks API, and 1 more. Tagged areas include Company, Website Monitoring, Web Agencies, Analytics, and Consent Management.


  The Ellisium Watch catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Ellisium Watch''s developer surface includes authentication, documentation, getting-started guide, and 25 more developer resources.'
plans:
- name: Ellisium Watch Plans Pricing
  plan_count: 2
  slug: ellisium-io-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 3
  name: Ellisium Watch Rate Limits
  slug: ellisium-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Ellisium Watch API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: ellisium-io-rules
scopes:
- name: Ellisium Watch Scopes
  scope_count: 1
  slug: ellisium-io-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 38.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.65
      facet: regulatory
      mean: 15.1
      score: 32.8
      weight: 0.15
    base: 36.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.86
  coverage:
    artifact_dirs: 25
    catalog_earned: 73.2
    catalog_earned_first_party: 20.0
    catalog_gap: 41.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 27.3
    developer_ergonomics: 34.3
    discoverability: 75.0
    operational_transparency: 42.9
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
    score: 32.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Ellisium Watch Authentication
  slug: ellisium-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Ellisium Watch Domain Security
  slug: ellisium-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: ellisium-io-manage-alert-webhooks
  slug: ellisium-io-manage-alert-webhooks
  url: https://artifacts.apis.io/ellisium-io/skills/ellisium-io-manage-alert-webhooks.md
- name: ellisium-io-triage-client-site-problems
  slug: ellisium-io-triage-client-site-problems
  url: https://artifacts.apis.io/ellisium-io/skills/ellisium-io-triage-client-site-problems.md
slug: ellisium-io
tags:
- Company
- Website Monitoring
- Web Agencies
- Analytics
- Consent Management
- MCP
- Webhook
website: https://ellisium.io/
---
