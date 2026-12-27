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
  dimensions:
    agent_card: false
    agent_skills: false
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: full
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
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
  score: 29.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: osmAPI Agentic Access
  operation_count: 4
  slug: osmapi-agentic-access
  summary_line: 4 operations · 2 acting
api_count: 4
apis:
- baseURL: https://api.osmapi.com/v1
  baseurl_source: declared
  description: The Messages API from osmAPI — 1 operation(s) for messages.
  name: osmAPI Messages API
  slug: osmapi-messages-api
- baseURL: https://api.osmapi.com/v1
  baseurl_source: declared
  description: The Models API from osmAPI — 1 operation(s) for models.
  name: osmAPI Models API
  slug: osmapi-models-api
- baseURL: https://api.osmapi.com
  baseurl_source: contract
  description: The OsmAPI Health API API from osmAPI — 1 operation(s) for osmapi health api.
  name: osmAPI Health API
  slug: osmapi-osmapi-health-api-api
- baseURL: https://api.osmapi.com/v1
  baseurl_source: declared
  description: The Chat Completions API from osmAPI — 1 operation(s) for chat completions.
  name: osmAPI Chat Completions API
  slug: osmapi-chat-completions-api
artifact_total: 22
collections:
- collection_type: open
  name: osmAPI Anthropic Messages API
  slug: open-osmapi-anthropic-messages
- collection_type: open
  name: osmAPI Anthropic Messages Chat API
  slug: open-osmapi-chat-api
- collection_type: open
  name: osmAPI Chat Completions API
  slug: open-osmapi-chat-completions
- collection_type: open
  name: osmAPI Health API
  slug: open-osmapi-health
- collection_type: open
  name: osmAPI Anthropic Chat Messages API
  slug: open-osmapi-messages-api
- collection_type: open
  name: osmAPI Anthropic Messages Chat Models API
  slug: open-osmapi-models-api
- collection_type: open
  name: osmAPI Models API
  slug: open-osmapi-models
- collection_type: open
  name: osmAPI Anthropic Messages Chat OsmAPI Health API API
  slug: open-osmapi-osmapi-health-api-api
common:
- group: commercial
  href: https://artifacts.apis.io/osmapi/plans/osmapi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/osmapi-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/osmapi/finops/osmapi-finops.yml
  title: ''
  type: FinOps
  url: finops/osmapi-finops.yml
- group: other
  href: https://artifacts.apis.io/osmapi/capabilities/osmapi-capability-edges.yml
  title: osmAPI Business Capability Map
  type: CapabilityMap
  url: capabilities/osmapi-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://osmapi.com
- group: agent
  href: https://artifacts.apis.io/osmapi/agentic-access/osmapi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/osmapi-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/osmapi/security/osmapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/osmapi-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/osmapi/authentication/osmapi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/osmapi-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/openstreetmap
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/osm-api
- group: start
  title: ''
  type: Portal
  url: https://www.osmapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.osmapi.com/
- group: other
  title: ''
  type: Dashboard
  url: https://app.osmapi.com/
- group: auth
  title: ''
  type: Authentication
  url: https://docs.osmapi.com/features/api-keys
- group: operate
  title: ''
  type: RateLimits
  url: https://docs.osmapi.com/resources/rate-limits
- group: other
  title: ''
  type: Routing
  url: https://docs.osmapi.com/features/routing
- group: other
  title: ''
  type: Caching
  url: https://docs.osmapi.com/features/caching
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.osmapi.com/features/cost-breakdown
- group: design
  href: https://artifacts.apis.io/osmapi/json-ld/osmapi-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/osmapi-context.jsonld
- group: docs
  href: https://artifacts.apis.io/osmapi/json-schema/osmapi-chat-completion-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/osmapi-chat-completion-schema.json
- group: docs
  href: https://artifacts.apis.io/osmapi/json-schema/osmapi-model-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/osmapi-model-schema.json
created: '2026-03-21'
description: osmAPI is a unified AI gateway that routes requests to OpenAI, Anthropic, Google, and 14+ LLM providers through a single API. Drop-in compatible with the OpenAI SDK, it provides smart routing, streaming, function calling, web search, response healing, embeddings, audio, and realtime endpoints.
finops:
- has_sources: true
  method: generated
  name: osmAPI Finops
  primary_unit: ''
  service_category: AI Infrastructure
  slug: osmapi-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/osmapi.png
json_schemas:
- name: osmAPI Chat Completion Response
  property_count: 7
  slug: osmapi-chat-completion
- name: osmAPI Model
  property_count: 19
  slug: osmapi-model
jsonld:
- class_count: 4
  name: Osmapi Context
  property_count: 6
  slug: osmapi-context
layout: provider
modified: '2026-09-16'
name: osmAPI
nav: Providers
network: true
overview: 'osmAPI publishes 4 API contracts indexed on the [APIs.io](https://apis.io/) network, including Messages API, Models API, Health API, and 1 more. Tagged areas include Artificial Intelligence, Anthropic, Gateways, LLM, and OpenAI.


  The osmAPI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  osmAPI''s developer surface includes authentication, developer portal, documentation, pricing, and 16 more developer resources.'
plans:
- name: osmAPI Plans Pricing
  plan_count: 3
  slug: osmapi-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 3
  name: osmAPI Rate Limits
  slug: osmapi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: osmAPI — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: osmapi-jsonschema-spectral-rules
score:
  band: thin
  composite: 29.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.69
  coverage:
    artifact_dirs: 16
    catalog_earned: 54.3
    catalog_earned_first_party: 0.0
    catalog_gap: 60.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 9.8
    contract_quality: 59.9
    developer_ergonomics: 19.8
    discoverability: 71.4
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/osmapi/osmapi-2026-06-20T191217.png
security:
- kind: authentication
  name: osmAPI Authentication
  slug: osmapi-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: osmAPI Domain Security
  slug: osmapi-domain-security
  summary_line: TLSv1.3 · DMARC
slug: osmapi
tags:
- Artificial Intelligence
- Anthropic
- Gateways
- LLM
- OpenAI
- Routing
website: https://osmapi.com
---
