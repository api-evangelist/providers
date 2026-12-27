---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - rate-limits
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: PanelCompare Agentic Access
  operation_count: 15
  slug: panelcompare-com-agentic-access
  summary_line: 15 operations
api_count: 1
apis:
- baseURL: https://panelcompare.com/api/v1
  baseurl_source: declared
  description: 'Keyless, read-only JSON API over the PanelCompare index: panel profiles and trust scores, per-service offers and prices, the daily price index, market statistics, a world census of SMM panels, and bul'
  name: PanelCompare API
  slug: panelcompare-api
- description: Remote, read-only Model Context Protocol server (Streamable HTTP, no key) exposing the PanelCompare index as tools for searching panels, comparing service prices, reading the price index and census.
  name: PanelCompare MCP Server
  slug: panelcompare-mcp
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/panelcompare-com/agentic-access/panelcompare-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/panelcompare-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/panelcompare-com/plans/panelcompare-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/panelcompare-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/panelcompare-com/rules/panelcompare-com-rules.yml
  title: ''
  type: Spectral
  url: rules/panelcompare-com-rules.yml
- group: design
  href: https://artifacts.apis.io/panelcompare-com/json-ld/panelcompare-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/panelcompare-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/panelcompare-com/vocabulary/panelcompare-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/panelcompare-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/panelcompare-com/data-model/panelcompare-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/panelcompare-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/panelcompare-com/conventions/panelcompare-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/panelcompare-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/panelcompare-com/errors/panelcompare-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/panelcompare-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/panelcompare-com/conformance/panelcompare-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/panelcompare-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/panelcompare-com/llms/panelcompare-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/panelcompare-com-llms.txt
- group: other
  href: https://artifacts.apis.io/panelcompare-com/hosts/panelcompare-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/panelcompare-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/panelcompare-com/vendors/panelcompare-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/panelcompare-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/panelcompare-com/security/panelcompare-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/panelcompare-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://panelcompare.com
- group: docs
  title: ''
  type: Documentation
  url: https://panelcompare.com/guides
- group: docs
  title: ''
  type: APIReference
  url: https://panelcompare.com/api-docs
- group: company
  title: ''
  type: Blog
  url: https://panelcompare.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://panelcompare.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://panelcompare.com/privacy
- group: start
  title: ''
  type: Login
  url: https://panelcompare.com/for-panels/sign-in
- group: commercial
  title: ''
  type: Pricing
  url: https://panelcompare.com/api-docs
- group: commercial
  title: ''
  type: License
  url: https://creativecommons.org/licenses/by/4.0/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://panelcompare.com/llms.txt
- group: docs
  title: ''
  type: Documentation
  url: https://panelcompare.com/api-docs
created: '2026-12-17'
description: PanelCompare is an independent price-comparison index for SMM panels -- wholesale resellers of social-media engagement such as followers, likes, views and plays. It tracks per-service prices, feature sets, uptime and trust scores across more than a hundred named panels, and publishes the data openly under CC BY 4.0 through a keyless read-only JSON API, bulk CSV/JSON downloads, an OpenAPI 3.1 description, an llms.txt index and a remote no-key MCP server.
image: https://panelcompare.com/api/og/home.png
json_schemas:
- name: AdvertisingOptions
  property_count: 6
  slug: panelcompare-com-advertising-options
- name: Offer
  property_count: 14
  slug: panelcompare-com-offer
- name: Panel
  property_count: 29
  slug: panelcompare-com-panel
- name: PriceIndexRow
  property_count: 18
  slug: panelcompare-com-price-index-row
- name: ServicePriceIndex
  property_count: 11
  slug: panelcompare-com-service-price-index
- name: Service
  property_count: 9
  slug: panelcompare-com-service
jsonld:
- class_count: 9
  name: Panelcompare Com Context
  property_count: 87
  slug: panelcompare-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at panelcompare.com; 9 tools listed.
  name: PanelCompare MCP server
  slug: panelcompare-mcp-server
modified: '2026-12-17'
name: PanelCompare
nav: Providers
network: true
overview: 'PanelCompare publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs. Tagged areas include Price Comparison, Open Data, Social Media Marketing, Market Data, and MCP.


  The PanelCompare catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PanelCompare''s developer surface includes documentation, API reference, engineering blog, pricing, and 20 more developer resources.'
plans:
- name: PanelCompare Plans Pricing
  plan_count: 1
  slug: panelcompare-com-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: PanelCompare Rate Limits
  slug: panelcompare-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: PanelCompare API Rules
  rule_count: 56
  severity_counts:
    error: 52
    hint: 0
    info: 3
    warn: 1
  slug: panelcompare-com-rules
score:
  band: developing
  composite: 41.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.2
      facet: regulatory
      mean: 20.6
      score: 19.3
      weight: 0.15
    base: 41.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.73
  coverage:
    artifact_dirs: 20
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 69.7
    developer_ergonomics: 18.6
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: PanelCompare Domain Security
  slug: panelcompare-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: panelcompare-com
tags:
- Price Comparison
- Open Data
- Social Media Marketing
- Market Data
- MCP
- No Authentication
website: https://panelcompare.com
---
