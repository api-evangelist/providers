---
access_model:
  confidence: medium
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - rate-limits
  - security
  trial: true
  try_now: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://app.deyaho.com/api/v1
  baseurl_source: declared
  description: Deyaho REST API for managing AI agents, their channels, integrations and webhooks, and exporting conversation data. Contract generated from the documentation at app.deyaho.com/api-docs by API Evangeli
  name: Deyaho API
  slug: deyaho-com-api
- description: Remote MCP server (Streamable HTTP) that lets AI agents place real outbound phone calls with a Deyaho AI voice agent and retrieve the summary, collected data and transcript. Tool listing is anonymous;
  name: Deyaho Phone Calls MCP
  slug: deyaho-phone-calls-mcp
artifact_total: 18
asyncapis:
- description: ''
  name: Deyaho Com Webhooks
  slug: deyaho-com-webhooks
common:
- group: build
  href: https://artifacts.apis.io/deyaho-com/mcp/deyaho-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/deyaho-com-tool-crosswalk.yml
- group: operate
  href: https://artifacts.apis.io/deyaho-com/rate-limits/deyaho-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/deyaho-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/deyaho-com/plans/deyaho-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/deyaho-com-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/deyaho-com/integrations/deyaho-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/deyaho-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/deyaho-com/vendors/deyaho-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/deyaho-com-vendors.yml
- group: other
  href: https://artifacts.apis.io/deyaho-com/capabilities/deyaho-com-capability-edges.yml
  title: Deyaho Business Capability Map
  type: CapabilityMap
  url: capabilities/deyaho-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/deyaho-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/deyaho-com/well-known/deyaho-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/deyaho-com-well-known.yml
- group: design
  href: https://artifacts.apis.io/deyaho-com/rules/deyaho-com-rules.yml
  title: ''
  type: Spectral
  url: rules/deyaho-com-rules.yml
- group: design
  href: https://artifacts.apis.io/deyaho-com/json-ld/deyaho-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/deyaho-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/deyaho-com/vocabulary/deyaho-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/deyaho-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/deyaho-com/asyncapi/deyaho-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/deyaho-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/deyaho-com/data-model/deyaho-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/deyaho-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/deyaho-com/conformance/deyaho-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/deyaho-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/deyaho-com/llms/deyaho-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/deyaho-com-llms.txt
- group: other
  href: https://artifacts.apis.io/deyaho-com/hosts/deyaho-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/deyaho-com-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://app.deyaho.com/login
- group: auth
  href: https://artifacts.apis.io/deyaho-com/security/deyaho-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deyaho-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://deyaho.com/
- group: docs
  title: ''
  type: Documentation
  url: https://app.deyaho.com/api-docs
- group: commercial
  title: ''
  type: Pricing
  url: https://deyaho.com/en/pricing
- group: company
  title: ''
  type: Blog
  url: https://deyaho.com/en/blog
- group: agent
  title: ''
  type: MCPServer
  url: https://mcp.deyaho.com/mcp
- group: start
  title: ''
  type: SignUp
  url: https://app.deyaho.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://deyaho.com/privacidad
- group: commercial
  title: ''
  type: TermsOfService
  url: https://deyaho.com/terminos
- group: docs
  title: ''
  type: APIReference
  url: https://app.deyaho.com/api-docs
created: '2026-11-05'
description: Deyaho (Renue Systems Madrid SL) offers AI-powered voice and text agents that operate 24/7 in over 30 languages over WhatsApp, phone, web chat, social media and email, letting businesses automate customer service, sales and management. Developers can manage agents through a REST API with webhooks documented at app.deyaho.com/api-docs, and AI agents can place real outbound phone calls through the public Deyaho Phone Calls MCP server at mcp.deyaho.com/mcp (OAuth sign-in or API key), prepaid at 0.25 USD per connected minute with no monthly plan and one free trial minute for new accounts.
image: https://deyaho.com/og-home.jpg
json_schemas:
- name: GetApiV1AgentsCkq1Response
  property_count: 9
  slug: deyaho-com-get-api-v1-agents-ckq1-response
- name: GetApiV1ExportResponse
  property_count: 7
  slug: deyaho-com-get-api-v1-export-response
- name: GetExportResponse
  property_count: 7
  slug: deyaho-com-get-export-response
- name: PatchAgentsIdRequest
  property_count: 9
  slug: deyaho-com-patch-agents-id-request
- name: PostAgentsRequest
  property_count: 5
  slug: deyaho-com-post-agents-request
- name: PutIntegrationsWebhookRequest
  property_count: 3
  slug: deyaho-com-put-integrations-webhook-request
jsonld:
- class_count: 33
  name: Deyaho Com Context
  property_count: 44
  slug: deyaho-com-context
layout: provider
mcp_servers:
- description: Public MCP server for real phone calls (provider statement)
  name: Deyaho MCP Server
  slug: mcp
modified: '2026-12-06'
name: Deyaho
nav: Providers
network: true
overview: 'Deyaho is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Voice, Text, Multilingual, and Automation.


  The Deyaho catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Deyaho''s developer surface includes documentation, pricing, engineering blog, signup flow, API reference, and 22 more developer resources.'
plans:
- name: Deyaho Plans Pricing
  plan_count: 2
  slug: deyaho-com-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 3
  name: Deyaho Rate Limits
  slug: deyaho-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Deyaho API Rules
  rule_count: 48
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 3
  slug: deyaho-com-rules
score:
  band: developing
  composite: 41.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 40.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.97
  coverage:
    artifact_dirs: 23
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 36.8
    developer_ergonomics: 20.3
    discoverability: 75.0
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.0
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Deyaho Domain Security
  slug: deyaho-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: deyaho-com-create-agent-with-kb-and-channel
  slug: deyaho-com-create-agent-with-kb-and-channel
  url: https://artifacts.apis.io/deyaho-com/skills/deyaho-com-create-agent-with-kb-and-channel.md
- name: deyaho-com-create-and-fetch-agent
  slug: deyaho-com-create-and-fetch-agent
  url: https://artifacts.apis.io/deyaho-com/skills/deyaho-com-create-and-fetch-agent.md
- name: deyaho-com-integrations-setup
  slug: deyaho-com-integrations-setup
  url: https://artifacts.apis.io/deyaho-com/skills/deyaho-com-integrations-setup.md
slug: deyaho-com
tags:
- Artificial Intelligence
- Voice
- Text
- Multilingual
- Automation
- Company
website: https://deyaho.com/
---
