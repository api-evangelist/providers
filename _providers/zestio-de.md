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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 42.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Zestio provides a REST API for AI‑powered real‑estate image enhancement, virtual staging and other tools.
  name: Zestio API
  slug: zestio-api
- baseURL: https://www.zestio.de
  baseurl_source: declared
  description: Zestio API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-29); not the provider's own document.
  name: Zestio API
  slug: zestio-de-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/zestio-de/capabilities/zestio-de-capability-edges.yml
  title: Zestio Business Capability Map
  type: CapabilityMap
  url: capabilities/zestio-de-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/zestio-de/plans/zestio-de-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zestio-de-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/zestio-de/rules/zestio-de-rules.yml
  title: ''
  type: Spectral
  url: rules/zestio-de-rules.yml
- group: design
  href: https://artifacts.apis.io/zestio-de/json-ld/zestio-de-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zestio-de-context.jsonld
- group: design
  href: https://artifacts.apis.io/zestio-de/vocabulary/zestio-de-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zestio-de-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/zestio-de/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/zestio-de/data-model/zestio-de-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zestio-de-data-model.yml
- group: design
  href: https://artifacts.apis.io/zestio-de/conformance/zestio-de-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zestio-de-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zestio-de/llms/zestio-de-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zestio-de-llms.txt
- group: agent
  href: https://artifacts.apis.io/zestio-de/mcp/zestio-de-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/zestio-de-mcp.yml
- group: agent
  href: https://artifacts.apis.io/zestio-de/well-known/zestio-de-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zestio-de-well-known.yml
- group: other
  href: https://artifacts.apis.io/zestio-de/hosts/zestio-de-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zestio-de-hosts.yml
- group: other
  href: https://artifacts.apis.io/zestio-de/vendors/zestio-de-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zestio-de-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zestio.de/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zestio.de/privacy
- group: auth
  href: https://artifacts.apis.io/zestio-de/security/zestio-de-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zestio-de-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.zestio.de/en
- group: docs
  title: ''
  type: Documentation
  url: https://www.zestio.de/en/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.zestio.de/en/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.zestio.de/en/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.zestio.de/en/blog
- group: company
  title: ''
  type: About
  url: https://www.zestio.de/en/ueber-uns
- group: operate
  title: ''
  type: Support
  url: https://www.zestio.de/en/help
coverage:
  checked: '2026-11-29'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI spec is available.
  evidence:
  - status: 200
    url: https://www.zestio.de/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-29'
description: Zestio is an AI platform for real estate marketing, offering tools that enhance property photos, provide virtual staging, generate floor plans, and create marketing brochures quickly. It serves agents and owners to reduce costs, shorten time on market, and increase enquiry rates through automated media production.
json_schemas:
- name: GetApiCreditsResponse
  property_count: 4
  slug: zestio-de-get-api-credits-response
- name: GetApiKeysResponse
  property_count: 7
  slug: zestio-de-get-api-keys-response
- name: PostApiCreditsRequest
  property_count: 3
  slug: zestio-de-post-api-credits-request
- name: PostApiEnhanceRequest
  property_count: 2
  slug: zestio-de-post-api-enhance-request
- name: PostApiEnhanceResponse
  property_count: 5
  slug: zestio-de-post-api-enhance-response
- name: PostApiMcpRequest
  property_count: 4
  slug: zestio-de-post-api-mcp-request
jsonld:
- class_count: 9
  name: Zestio De Context
  property_count: 24
  slug: zestio-de-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.zestio.de.
  name: Zestio MCP Server
  slug: zestio-de-mcp-yml
modified: '2026-11-29'
name: Zestio
nav: Providers
network: true
overview: 'Zestio is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Artificial Intelligence, Media, Virtual Staging, and Marketing.


  The Zestio catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Zestio''s developer surface includes documentation, API reference, pricing, engineering blog, support, and 18 more developer resources.'
plans:
- name: Zestio Plans Pricing
  plan_count: 7
  slug: zestio-de-plans-pricing
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Zestio API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: zestio-de-rules
score:
  band: thin
  composite: 36.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 35.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.28
  coverage:
    artifact_dirs: 20
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 29.5
    discoverability: 81.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.3
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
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
- kind: domain-security
  name: Zestio Domain Security
  slug: zestio-de-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zestio-de
tags:
- Real Estate
- Artificial Intelligence
- Media
- Virtual Staging
- Marketing
website: https://www.zestio.de/en
---
