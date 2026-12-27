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
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 1
  name: Recordwire Agentic Access
  operation_count: 10
  slug: recordwirehq-com-agentic-access
  summary_line: 10 operations · 3 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.recordwirehq.com
  baseurl_source: declared
  description: The Businesses API from Recordwire — 3 operation(s) for businesses.
  name: Recordwire Businesses API
  slug: recordwirehq-com-businesses-api
- baseURL: https://api.recordwirehq.com
  baseurl_source: declared
  description: The Events API from Recordwire — 1 operation(s) for events.
  name: Recordwire Events API
  slug: recordwirehq-com-events-api
- baseURL: https://api.recordwirehq.com
  baseurl_source: declared
  description: The Sources API from Recordwire — 1 operation(s) for sources.
  name: Recordwire Sources API
  slug: recordwirehq-com-sources-api
- baseURL: https://api.recordwirehq.com
  baseurl_source: declared
  description: The Subscriptions API from Recordwire — 3 operation(s) for subscriptions.
  name: Recordwire Subscriptions API
  slug: recordwirehq-com-subscriptions-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/recordwirehq-com/capabilities/recordwirehq-com-capability-edges.yml
  title: Recordwire Business Capability Map
  type: CapabilityMap
  url: capabilities/recordwirehq-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/recordwirehq-com/agentic-access/recordwirehq-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/recordwirehq-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/recordwirehq-com/rules/recordwirehq-com-rules.yml
  title: ''
  type: Spectral
  url: rules/recordwirehq-com-rules.yml
- group: design
  href: https://artifacts.apis.io/recordwirehq-com/json-ld/recordwirehq-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/recordwirehq-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/recordwirehq-com/vocabulary/recordwirehq-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/recordwirehq-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/recordwirehq-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/recordwirehq-com/data-model/recordwirehq-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/recordwirehq-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/recordwirehq-com/errors/recordwirehq-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/recordwirehq-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/recordwirehq-com/conformance/recordwirehq-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/recordwirehq-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/recordwirehq-com/llms/recordwirehq-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/recordwirehq-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/recordwirehq-com/mcp/recordwirehq-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/recordwirehq-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/recordwirehq-com/hosts/recordwirehq-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/recordwirehq-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/recordwirehq-com/vendors/recordwirehq-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/recordwirehq-com-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://recordwirehq.com/app/webhooks
- group: auth
  href: https://artifacts.apis.io/recordwirehq-com/authentication/recordwirehq-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/recordwirehq-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/recordwirehq-com/security/recordwirehq-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/recordwirehq-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://recordwirehq.com/
- group: docs
  title: ''
  type: Documentation
  url: https://recordwirehq.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://recordwirehq.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://recordwirehq.com/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://recordwirehq.com/trial
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://recordwirehq.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://recordwirehq.com/terms
created: '2026-11-23'
description: Recordwire provides a change feed API delivering real-time business registry events for newly formed companies across multiple US states. It aggregates formation data and subsequent updates, offering subscription plans per state or region, with webhook support for developers to integrate fresh company information into their applications.
image: https://recordwirehq.com/og/home.png
json_schemas:
- name: Business
  property_count: 21
  slug: recordwirehq-com-business
- name: Delivery
  property_count: 9
  slug: recordwirehq-com-delivery
- name: Event
  property_count: 6
  slug: recordwirehq-com-event
- name: Source
  property_count: 6
  slug: recordwirehq-com-source
- name: Subscription
  property_count: 13
  slug: recordwirehq-com-subscription
jsonld:
- class_count: 8
  name: Recordwirehq Com Context
  property_count: 54
  slug: recordwirehq-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.recordwirehq.com.
  name: Recordwire MCP Server
  slug: recordwirehq-com-mcp-yml
modified: '2026-11-23'
name: Recordwire
nav: Providers
network: true
overview: 'Recordwire publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Businesses API, Events API, Sources API, and 1 more. Tagged areas include Business Data, Company Formation, Webhook, Market Intelligence, and KYB.


  The Recordwire catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Recordwire''s developer surface includes authentication, documentation, API reference, pricing, signup flow, and 18 more developer resources.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Recordwire API Rules
  rule_count: 48
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 3
  slug: recordwirehq-com-rules
score:
  band: developing
  composite: 39.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.38
  coverage:
    artifact_dirs: 21
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 64.0
    developer_ergonomics: 29.7
    discoverability: 75.0
    operational_transparency: 7.1
  previous_composite: 39.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Recordwire Authentication
  slug: recordwirehq-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Recordwire Domain Security
  slug: recordwirehq-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: list-businesses
  slug: recordwirehq-com-list-businesses
  url: https://artifacts.apis.io/recordwirehq-com/skills/recordwirehq-com-list-businesses.md
slug: recordwirehq-com
tags:
- Business Data
- Company Formation
- Webhook
- Market Intelligence
- KYB
- State Records
website: https://recordwirehq.com/
---
