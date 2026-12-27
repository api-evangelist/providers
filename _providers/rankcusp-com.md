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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Read‑only REST API and MCP endpoint for rankcusp data. Provides keyword rankings, metadata, and competitor analysis.
  name: ASO API and MCP
  slug: aso-api-and-mcp
- description: 'rankcusp API as documented publicly: 4 operations. Contract generated from the documentation by API Evangelist (2026-11-22); not the provider''s own document.'
  name: rankcusp API
  slug: rankcusp-com-api
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/rankcusp-com/plans/rankcusp-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rankcusp-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rankcusp-com/rules/rankcusp-com-rules.yml
  title: ''
  type: Spectral
  url: rules/rankcusp-com-rules.yml
- group: design
  href: https://artifacts.apis.io/rankcusp-com/json-ld/rankcusp-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rankcusp-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/rankcusp-com/vocabulary/rankcusp-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rankcusp-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/rankcusp-com/data-model/rankcusp-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rankcusp-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/rankcusp-com/conformance/rankcusp-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rankcusp-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rankcusp-com/llms/rankcusp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rankcusp-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/rankcusp-com/mcp/rankcusp-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rankcusp-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/rankcusp-com/hosts/rankcusp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rankcusp-com-hosts.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://rankcusp.com/en/pricing
- group: start
  title: ''
  type: Login
  url: https://rankcusp.com/en/signin
- group: docs
  title: ''
  type: Documentation
  url: https://rankcusp.com/en/docs
- group: auth
  href: https://artifacts.apis.io/rankcusp-com/security/rankcusp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rankcusp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rankcusp.com/
coverage:
  checked: '2026-11-22'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://rankcusp.com/en/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: RankCusp provides App Store Optimization tools that measure keyword rankings, metadata waste, and competitor analysis to help app publishers improve their visibility. The platform offers free tools, detailed guides, and a paid service with advanced features, targeting agencies and studios. It operates globally with multilingual support and emphasizes data-driven ASO strategies.
image: https://rankcusp.com/seo/og.png
json_schemas:
- name: GetApiV1KeywordsResponse
  property_count: 3
  slug: rankcusp-com-get-api-v1-keywords-response
- name: PostApiMcpRequest
  property_count: 4
  slug: rankcusp-com-post-api-mcp-request
jsonld:
- class_count: 2
  name: Rankcusp Com Context
  property_count: 7
  slug: rankcusp-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at rankcusp.com.
  name: rankcusp MCP Server
  slug: rankcusp-com-mcp-yml
modified: '2026-11-22'
name: rankcusp
nav: Providers
network: true
overview: 'rankcusp is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include ASO, Mobile, Analytics, SEO, and Software-as-a-Service.


  The rankcusp catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  rankcusp''s developer surface includes pricing, documentation, and 12 more developer resources.'
plans:
- name: rankcusp Plans Pricing
  plan_count: 3
  slug: rankcusp-com-plans-pricing
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: rankcusp API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: rankcusp-com-rules
score:
  band: emerging
  composite: 20.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 21.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.6
  coverage:
    artifact_dirs: 17
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 21.1
    developer_ergonomics: 0.0
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.6
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: rankcusp Domain Security
  slug: rankcusp-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: rankcusp-com
tags:
- ASO
- Mobile
- Analytics
- SEO
- Software-as-a-Service
website: https://rankcusp.com/
---
