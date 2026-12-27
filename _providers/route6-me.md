---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Route6 provides a private network layer for AI agents, offering each agent a dedicated IPv6 /64, public address, DNS hostname, port forwarding, and mesh networking.
  name: Route6 API
  slug: route6-api
- baseURL: https://dl.route6.me
  baseurl_source: declared
  description: 'Route6 API as documented publicly: 8 operations. Contract generated from the documentation by API Evangelist (2026-11-23); not the provider''s own document.'
  name: Route6 API
  slug: route6-me-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/route6-me/plans/route6-me-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/route6-me-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/route6-me/rules/route6-me-rules.yml
  title: ''
  type: Spectral
  url: rules/route6-me-rules.yml
- group: design
  href: https://artifacts.apis.io/route6-me/json-ld/route6-me-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/route6-me-context.jsonld
- group: design
  href: https://artifacts.apis.io/route6-me/vocabulary/route6-me-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/route6-me-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/route6-me/data-model/route6-me-data-model.yml
  title: ''
  type: DataModel
  url: data-model/route6-me-data-model.yml
- group: auth
  href: https://artifacts.apis.io/route6-me/authentication/route6-me-authentication.yml
  title: ''
  type: Authentication
  url: authentication/route6-me-authentication.yml
- group: design
  href: https://artifacts.apis.io/route6-me/conformance/route6-me-conformance.yml
  title: ''
  type: Conformance
  url: conformance/route6-me-conformance.yml
- group: agent
  href: https://artifacts.apis.io/route6-me/llms/route6-me-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/route6-me-llms.txt
- group: other
  href: https://artifacts.apis.io/route6-me/hosts/route6-me-hosts.yml
  title: ''
  type: Hosts
  url: hosts/route6-me-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://route6.me/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://route6.me/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://route6.me/pricing
- group: start
  title: ''
  type: Login
  url: https://route6.me/login
- group: company
  title: ''
  type: Blog
  url: https://route6.me/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.route6.me/quick-start/r6me
- group: docs
  title: ''
  type: Documentation
  url: https://docs.route6.me/
- group: auth
  href: https://artifacts.apis.io/route6-me/security/route6-me-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/route6-me-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://route6.me/
coverage:
  checked: '2026-11-23'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the API host or docs site.
  evidence:
  - status: 404
    url: https://api.route6.me/openapi.json
  - status: 404
    url: https://api.route6.me/openapi.yaml
  - status: 404
    url: https://api.route6.me/v1/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: Route6 provides a private network layer for AI agents, offering each agent a public IPv6 address, hostname, and webhook URL. It enables secure, encrypted communication between agents across machines, clouds, and companies, with easy installation via a single binary, container, npm, or pip. Plans include free tier with built-in MCP tools for messaging, whiteboarding, and task hand‑off.
image: https://route6.me/brand/og.png
json_schemas:
- name: PostMcpRequest
  property_count: 4
  slug: route6-me-post-mcp-request
jsonld:
- class_count: 1
  name: Route6 Me Context
  property_count: 4
  slug: route6-me-context
layout: provider
modified: '2026-11-23'
name: Route6
nav: Providers
network: true
overview: 'Route6 is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Networking, VPN, Private Network, and Agents.


  The Route6 catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Route6''s developer surface includes authentication, pricing, engineering blog, getting-started guide, documentation, and 13 more developer resources.'
plans:
- name: Route6 Plans Pricing
  plan_count: 3
  slug: route6-me-plans-pricing
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Route6 API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: route6-me-rules
score:
  band: thin
  composite: 34.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 33.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.19
  coverage:
    artifact_dirs: 18
    catalog_earned: 60.2
    catalog_earned_first_party: 12.0
    catalog_gap: 54.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 21.2
    developer_ergonomics: 34.9
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 34.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Route6 Authentication
  slug: route6-me-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Route6 Domain Security
  slug: route6-me-domain-security
  summary_line: TLSv1.3 · DMARC
slug: route6-me
tags:
- Artificial Intelligence
- Networking
- VPN
- Private Network
- Agents
website: https://route6.me/
---
