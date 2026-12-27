---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Analytics API for tracking product usage, events, and user identification.
  name: Ripples Metrics API
  slug: ripples-metrics-api
- baseURL: https://api.ripples.sh
  baseurl_source: declared
  description: 'Ripples Metrics API as documented publicly: 5 operations. Contract generated from the documentation by API Evangelist (2026-11-23); not the provider''s own document.'
  name: Ripples Metrics API
  slug: ripples-sh-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/ripples-sh/capabilities/ripples-sh-capability-edges.yml
  title: Ripples Metrics Business Capability Map
  type: CapabilityMap
  url: capabilities/ripples-sh-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/ripples-sh/plans/ripples-sh-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ripples-sh-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ripples-sh/rules/ripples-sh-rules.yml
  title: ''
  type: Spectral
  url: rules/ripples-sh-rules.yml
- group: design
  href: https://artifacts.apis.io/ripples-sh/json-ld/ripples-sh-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ripples-sh-context.jsonld
- group: design
  href: https://artifacts.apis.io/ripples-sh/vocabulary/ripples-sh-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ripples-sh-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ripples-sh/data-model/ripples-sh-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ripples-sh-data-model.yml
- group: design
  href: https://artifacts.apis.io/ripples-sh/conformance/ripples-sh-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ripples-sh-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ripples-sh/llms/ripples-sh-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ripples-sh-llms.txt
- group: agent
  href: https://artifacts.apis.io/ripples-sh/mcp/ripples-sh-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ripples-sh-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ripples-sh/well-known/ripples-sh-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ripples-sh-well-known.yml
- group: other
  href: https://artifacts.apis.io/ripples-sh/hosts/ripples-sh-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ripples-sh-hosts.yml
- group: other
  href: https://artifacts.apis.io/ripples-sh/vendors/ripples-sh-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ripples-sh-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ripples.sh/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ripples.sh/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://ripples.sh/pricing
- group: start
  title: ''
  type: Login
  url: https://app.ripples.sh/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/RipplesMetrics
- group: docs
  title: ''
  type: Documentation
  url: https://ripples.sh/docs
- group: company
  title: ''
  type: Blog
  url: https://ripples.sh/blog
- group: auth
  href: https://artifacts.apis.io/ripples-sh/security/ripples-sh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ripples-sh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ripples.sh/
coverage:
  checked: '2026-11-23'
  detail: Documentation is HTML without a published OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract.
  evidence:
  - status: 200
    url: https://ripples.sh/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: Ripples Metrics provides analytics for founders, aggregating traffic, search, ad spend, revenue and retention into a single dashboard per product and across all products. It offers real‑time tracking, revenue attribution via Stripe, Paddle, Polar and Lemon Squeezy, and integrates Google Ads and Search Console data. The service is free up to $1K MRR and then starts at $29/month, helping founders understand user acquisition, payment funnels, and retention cohorts.
image: https://ripples.sh/og-image.png
json_schemas:
- name: PostV1IngestAttributionRequest
  property_count: 4
  slug: ripples-sh-post-v1-ingest-attribution-request
- name: PostV1IngestAttributionResponse
  property_count: 4
  slug: ripples-sh-post-v1-ingest-attribution-response
- name: PostV1IngestBatchRequest
  property_count: 10
  slug: ripples-sh-post-v1-ingest-batch-request
- name: PostV1IngestBatchResponse
  property_count: 4
  slug: ripples-sh-post-v1-ingest-batch-response
- name: PostV1IngestIdentifyRequest
  property_count: 3
  slug: ripples-sh-post-v1-ingest-identify-request
- name: PostV1IngestSignupRequest
  property_count: 3
  slug: ripples-sh-post-v1-ingest-signup-request
jsonld:
- class_count: 6
  name: Ripples Sh Context
  property_count: 14
  slug: ripples-sh-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.ripples.sh requiring OAuth.
  name: Ripples Metrics MCP Server
  slug: ripples-sh-mcp-yml
modified: '2026-11-23'
name: Ripples Metrics
nav: Providers
network: true
overview: 'Ripples Metrics is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Analytics, Software-as-a-Service, Founders, and Dashboards.


  The Ripples Metrics catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Ripples Metrics'' developer surface includes pricing, documentation, engineering blog, and 18 more developer resources.'
plans:
- name: Ripples Metrics Plans Pricing
  plan_count: 3
  slug: ripples-sh-plans-pricing
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Ripples Metrics API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: ripples-sh-rules
score:
  band: thin
  composite: 35.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 34.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.99
  coverage:
    artifact_dirs: 20
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 11.6
    discoverability: 75.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.0
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ripples Metrics Domain Security
  slug: ripples-sh-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ripples-sh
tags:
- Company
- Analytics
- Software-as-a-Service
- Founders
- Dashboards
website: https://ripples.sh/
---
