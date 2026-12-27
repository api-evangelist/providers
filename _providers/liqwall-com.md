---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
  score: 12.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Market data and MCP API providing real‑time crypto market data and analytics.
  name: Liqwall MCP
  slug: liqwall-mcp
- description: 'Liqwall API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-02); not the provider''s own document.'
  name: Liqwall API
  slug: liqwall-com-api
artifact_total: 7
common:
- group: other
  href: https://artifacts.apis.io/liqwall-com/capabilities/liqwall-com-capability-edges.yml
  title: Liqwall Business Capability Map
  type: CapabilityMap
  url: capabilities/liqwall-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/liqwall-com/rules/liqwall-com-rules.yml
  title: ''
  type: Spectral
  url: rules/liqwall-com-rules.yml
- group: design
  href: https://artifacts.apis.io/liqwall-com/json-ld/liqwall-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/liqwall-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/liqwall-com/vocabulary/liqwall-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/liqwall-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/liqwall-com/data-model/liqwall-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/liqwall-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/liqwall-com/conformance/liqwall-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/liqwall-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/liqwall-com/llms/liqwall-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/liqwall-com-llms.txt
- group: other
  href: https://artifacts.apis.io/liqwall-com/hosts/liqwall-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/liqwall-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://liqwall.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://liqwall.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://liqwall.com/news
- group: auth
  href: https://artifacts.apis.io/liqwall-com/security/liqwall-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/liqwall-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://liqwall.com/
- group: docs
  title: ''
  type: Documentation
  url: https://liqwall.com/docs/mcp
- group: commercial
  href: https://artifacts.apis.io/liqwall-com/terms/liqwall-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/liqwall-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/liqwall-com/privacy/liqwall-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/liqwall-com-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/liqwall-com/data-license/liqwall-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/liqwall-com-data-license.yml
coverage:
  checked: '2026-11-02'
  detail: Documentation at https://liqwall.com/docs/mcp is HTML without a machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://liqwall.com/docs/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-02'
description: 'Liqwall provides crypto market data: liquidations, liquidation levels by exchange, order books of 14 exchanges, funding, open interest and Hyperliquid positions. Open endpoints need no key (/api/v1/free/fng, /api/v1/free/liqs, /api/v1/free/xmap), and its MCP server at https://liqwall.com/mcp is included in every plan, the free one too. Data download through the API with a key is on the Advanced plan ($499 a month).'
image: https://liqwall.com/brand/og.png
json_schemas:
- name: PostMcpRequest
  property_count: 4
  slug: liqwall-com-post-mcp-request
- name: PostMcpResponse
  property_count: 4
  slug: liqwall-com-post-mcp-response
jsonld:
- class_count: 2
  name: Liqwall Com Context
  property_count: 6
  slug: liqwall-com-context
layout: provider
modified: '2026-11-02'
name: Liqwall
nav: Providers
network: true
overview: 'Liqwall is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Cryptocurrency, Data, Visualization, Market Data, and Real-Time.


  The Liqwall catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Liqwall''s developer surface includes documentation and 16 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: Liqwall API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: liqwall-com-rules
score:
  band: emerging
  composite: 21.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 20.6
      score: 18.8
      weight: 0.15
    base: 22.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.93
  coverage:
    artifact_dirs: 22
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 22.2
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.9
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 18.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/liqwall-com/liqwall-com-2026-12-08T224912.png
security:
- kind: domain-security
  name: Liqwall Domain Security
  slug: liqwall-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: liqwall-com
tags:
- Cryptocurrency
- Data
- Visualization
- Market Data
- Real-Time
- Company
website: https://liqwall.com/
---
