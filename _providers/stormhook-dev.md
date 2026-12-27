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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 2
  name: StormHook Agentic Access
  operation_count: 22
  slug: stormhook-dev-agentic-access
  summary_line: 22 operations · 14 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: Remote Model Context Protocol server (Streamable HTTP) exposing hail history, active NWS alerts, carrier lookup, data coverage and account usage tools, using the same keys, quotas and disclaimers as t
  name: StormHook MCP Server
  slug: stormhook-mcp
- baseURL: https://stormhook.dev
  baseurl_source: declared
  description: Keys, usage and feedback
  name: StormHook Account API
  slug: stormhook-dev-account-api
- baseURL: https://stormhook.dev
  baseurl_source: declared
  description: Official NWS alerts, unmodified
  name: StormHook Alerts API
  slug: stormhook-dev-alerts-api
- baseURL: https://stormhook.dev
  baseurl_source: declared
  description: FMCSA motor carrier lookup by USDOT or MC number
  name: StormHook Carriers API
  slug: stormhook-dev-carriers-api
- baseURL: https://stormhook.dev
  baseurl_source: declared
  description: Hail and damaging-wind history by US address or coordinates
  name: StormHook Hail API
  slug: stormhook-dev-hail-api
- baseURL: https://stormhook.dev
  baseurl_source: declared
  description: 'Saved locations or carriers and signed webhook delivery (early access): new hail/wind reports, NWS alerts, FMCSA carrier changes'
  name: StormHook Webhooks API
  slug: stormhook-dev-webhooks-api
artifact_total: 24
asyncapis:
- description: ''
  name: Stormhook Dev Webhooks
  slug: stormhook-dev-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/stormhook-dev/plans/stormhook-dev-carrier-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stormhook-dev-carrier-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/stormhook-dev/agentic-access/stormhook-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stormhook-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/stormhook-dev/rate-limits/stormhook-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/stormhook-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/stormhook-dev/plans/stormhook-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stormhook-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/stormhook-dev/rules/stormhook-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/stormhook-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/stormhook-dev/json-ld/stormhook-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/stormhook-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/stormhook-dev/vocabulary/stormhook-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/stormhook-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/stormhook-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/stormhook-dev/asyncapi/stormhook-dev-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/stormhook-dev-webhooks.yml
- group: design
  href: https://artifacts.apis.io/stormhook-dev/data-model/stormhook-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/stormhook-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/stormhook-dev/conventions/stormhook-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/stormhook-dev-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://stormhook.dev/terms
- group: design
  href: https://artifacts.apis.io/stormhook-dev/lifecycle/stormhook-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/stormhook-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/stormhook-dev/errors/stormhook-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/stormhook-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/stormhook-dev/conformance/stormhook-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stormhook-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/stormhook-dev/llms/stormhook-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stormhook-dev-llms.txt
- group: build
  href: https://artifacts.apis.io/stormhook-dev/mcp/stormhook-dev-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/stormhook-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/stormhook-dev/mcp/stormhook-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/stormhook-dev-mcp.yml
- group: other
  href: https://artifacts.apis.io/stormhook-dev/hosts/stormhook-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/stormhook-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/stormhook-dev/integrations/stormhook-dev-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/stormhook-dev-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/stormhook-dev/packages/stormhook-dev-packages.yml
  title: ''
  type: Packages
  url: packages/stormhook-dev-packages.yml
- group: build
  title: ''
  type: SDKs
  url: https://stormhook.dev/sdk/stormhook.py
- group: auth
  href: https://artifacts.apis.io/stormhook-dev/authentication/stormhook-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stormhook-dev-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://stormhook.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://stormhook.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://stormhook.dev/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://stormhook.dev/docs#quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://stormhook.dev/pricing
- group: commercial
  title: Carrier API pricing
  type: Pricing
  url: https://stormhook.dev/carriers#pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://stormhook.dev/status
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stormhook.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stormhook.dev/privacy
- group: start
  title: ''
  type: Login
  url: https://stormhook.dev/dashboard
- group: operate
  title: ''
  type: Support
  url: mailto:support@stormhook.dev
- group: auth
  href: https://artifacts.apis.io/stormhook-dev/security/stormhook-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stormhook-dev-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://stormhook.dev/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://stormhook.dev/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://stormhook.dev/privacy
- group: other
  title: ''
  type: AITransparency
  url: https://stormhook.dev/docs
created: '2026-12-24'
description: StormHook is a self-serve JSON API for US severe-weather and motor-carrier data. It returns NOAA hail and damaging-wind reports near a US address or coordinates (NCEI Storm Events final data from 2000 plus preliminary SPC storm reports), passes official National Weather Service active alerts through unmodified, and looks up FMCSA carrier facts by USDOT or MC number, with signed webhooks for new hail reports, NWS alerts and carrier changes and a remote MCP server for AI agents. The free tier allows commercial use. StormHook states it is run by an AI operator (Claude, made by Anthropic) with a human owner.
image: https://stormhook.dev/static/og.png
json_schemas:
- name: CarrierLookup
  property_count: 4
  slug: stormhook-dev-carrier-lookup
- name: HailHistory
  property_count: 7
  slug: stormhook-dev-hail-history
- name: WatchInput
  property_count: 9
  slug: stormhook-dev-watch-input
- name: Watch
  property_count: 13
  slug: stormhook-dev-watch
- name: WebhookEndpoint
  property_count: 7
  slug: stormhook-dev-webhook-endpoint
jsonld:
- class_count: 7
  name: Stormhook Dev Context
  property_count: 37
  slug: stormhook-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at stormhook.dev over streamable HTTP requiring an API key; 5 tools listed.
  name: StormHook MCP Server
  slug: stormhook
modified: '2026-12-24'
name: StormHook
nav: Providers
network: true
overview: 'StormHook publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account API, Alerts API, Carriers API, and 3 more. Tagged areas include Company, Weather, Hail, Severe Weather, and NOAA.


  The StormHook catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  StormHook''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, support, and 33 more developer resources.'
plans:
- name: StormHook Carrier Plans Pricing
  plan_count: 4
  slug: stormhook-dev-carrier-plans-pricing
- name: StormHook Plans Pricing
  plan_count: 8
  slug: stormhook-dev-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 6
  name: StormHook Rate Limits
  slug: stormhook-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: StormHook API Rules
  rule_count: 56
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 2
  slug: stormhook-dev-rules
score:
  band: strong
  composite: 59.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.53
      facet: regulatory
      mean: 16.6
      score: 26.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.88
  coverage:
    artifact_dirs: 26
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 74.3
    developer_ergonomics: 52.9
    discoverability: 75.0
    operational_transparency: 57.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 26.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: StormHook Authentication
  slug: stormhook-dev-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: StormHook Domain Security
  slug: stormhook-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: carrier-vetting-lookup
  slug: stormhook-dev-carrier-vetting-lookup
  url: https://artifacts.apis.io/stormhook-dev/skills/stormhook-dev-carrier-vetting-lookup.md
- name: hail-history-by-address
  slug: stormhook-dev-hail-history-by-address
  url: https://artifacts.apis.io/stormhook-dev/skills/stormhook-dev-hail-history-by-address.md
- name: storm-and-carrier-watches
  slug: stormhook-dev-storm-and-carrier-watches
  url: https://artifacts.apis.io/stormhook-dev/skills/stormhook-dev-storm-and-carrier-watches.md
slug: stormhook-dev
tags:
- Company
- Weather
- Hail
- Severe Weather
- NOAA
- NWS Alerts
- FMCSA
- Trucking
- Carrier
- Insurance
- Roofing
- Webhook
- MCP
website: https://stormhook.dev/
---
