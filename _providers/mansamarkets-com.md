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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 19.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Provides market data APIs for African exchanges as described on the developer portal.
  name: Mansa Markets API
  slug: mansa-markets-api
- description: 'Mansa Markets API as documented publicly: 21 operations. Contract generated from the documentation by API Evangelist (2026-11-17); not the provider''s own document.'
  name: Mansa Markets API
  slug: mansamarkets-com-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/mansamarkets-com/capabilities/mansamarkets-com-capability-edges.yml
  title: Mansa Markets Business Capability Map
  type: CapabilityMap
  url: capabilities/mansamarkets-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/mansamarkets-com/plans/mansamarkets-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mansamarkets-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mansamarkets-com/rules/mansamarkets-com-rules.yml
  title: ''
  type: Spectral
  url: rules/mansamarkets-com-rules.yml
- group: design
  href: https://artifacts.apis.io/mansamarkets-com/json-ld/mansamarkets-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mansamarkets-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/mansamarkets-com/vocabulary/mansamarkets-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mansamarkets-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mansamarkets-com/data-model/mansamarkets-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mansamarkets-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/mansamarkets-com/conformance/mansamarkets-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mansamarkets-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mansamarkets-com/llms/mansamarkets-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mansamarkets-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/mansamarkets-com/mcp/mansamarkets-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mansamarkets-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/mansamarkets-com/hosts/mansamarkets-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mansamarkets-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/mansamarkets-com/vendors/mansamarkets-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mansamarkets-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mansamarkets.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mansamarkets.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mansamarkets.com/pricing
- group: start
  title: ''
  type: Login
  url: https://www.mansamarkets.com/signin
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.mansamarkets.com/developers
- group: company
  title: ''
  type: Blog
  url: https://www.mansamarkets.com/blog
- group: auth
  href: https://artifacts.apis.io/mansamarkets-com/security/mansamarkets-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mansamarkets-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mansamarkets.com/
coverage:
  checked: '2026-11-18'
  detail: Developer portal pages load via JavaScript and no OpenAPI or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://www.mansamarkets.com/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-17'
description: Pan-African capital markets intelligence platform providing live stock prices, benchmark indices, disclosures, forex, commodities, and API access across major African exchanges. It offers real-time market data for NGX, JSE, EGX, BRVM, and other African stock exchanges, serving investors, analysts, and developers.
image: https://www.mansamarkets.com/og/default.png
json_schemas:
- name: GetApiV1MarketsExchangesNgxEtfsResolveSymbolResponse
  property_count: 5
  slug: mansamarkets-com-get-api-v1-markets-exchanges-ngx-etfs-resolve-symbol-response
- name: GetApiV1MarketsExchangesNgxEtfsResponse
  property_count: 5
  slug: mansamarkets-com-get-api-v1-markets-exchanges-ngx-etfs-response
- name: GetApiV1MarketsExchangesNgxEtfsSymbolResponse
  property_count: 5
  slug: mansamarkets-com-get-api-v1-markets-exchanges-ngx-etfs-symbol-response
- name: GetApiV1MarketsIndicesIndexcodeHistoryResponse
  property_count: 8
  slug: mansamarkets-com-get-api-v1-markets-indices-indexcode-history-response
jsonld:
- class_count: 4
  name: Mansamarkets Com Context
  property_count: 13
  slug: mansamarkets-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.mansamarkets.com.
  name: Mansa Markets MCP Server
  slug: mansamarkets-com-mcp-yml
modified: '2026-11-17'
name: Mansa Markets
nav: Providers
network: true
overview: 'Mansa Markets is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Data, African Markets, and Stock Data.


  The Mansa Markets catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Mansa Markets'' developer surface includes pricing, engineering blog, and 17 more developer resources.'
plans:
- name: Mansa Markets Plans Pricing
  plan_count: 4
  slug: mansamarkets-com-plans-pricing
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Mansa Markets API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: mansamarkets-com-rules
score:
  band: thin
  composite: 29.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 30.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.82
  coverage:
    artifact_dirs: 21
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 24.6
    developer_ergonomics: 11.6
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.8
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
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mansamarkets-com/mansamarkets-com-2026-12-08T225946.png
security:
- kind: domain-security
  name: Mansa Markets Domain Security
  slug: mansamarkets-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: mansamarkets-com
tags:
- Company
- Finance
- Data
- African Markets
- Stock Data
website: https://mansamarkets.com/
---
