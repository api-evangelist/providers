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
  band: agent-ready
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
    event_surface_described: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.hoplix.com
  baseurl_source: declared
  description: 'REST API v1.1 of Hoplix, an Italian print-on-demand and dropshipping platform: read the catalog of 230+ blank products, create campaigns with your designs, place orders that Hoplix prints and ships wo'
  name: Hoplix Print-on-Demand API
  slug: hoplix-print-on-demand-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/hoplix-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/hoplix-com/changelog/hoplix-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hoplix-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/hoplix-com/rules/hoplix-com-rules.yml
  title: ''
  type: Spectral
  url: rules/hoplix-com-rules.yml
- group: design
  href: https://artifacts.apis.io/hoplix-com/json-ld/hoplix-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hoplix-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/hoplix-com/vocabulary/hoplix-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hoplix-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hoplix-com/conformance/hoplix-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hoplix-com-conformance.yml
- group: design
  href: https://artifacts.apis.io/hoplix-com/data-model/hoplix-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hoplix-com-data-model.yml
- group: agent
  href: https://artifacts.apis.io/hoplix-com/llms/hoplix-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hoplix-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/hoplix-com/mcp/hoplix-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hoplix-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hoplix-com/well-known/hoplix-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hoplix-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/hoplix-com/hosts/hoplix-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hoplix-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/hoplix-com/vendors/hoplix-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hoplix-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hoplix.com/it/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hoplix.com/it/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://hoplix.com/en/custom/news/8
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.hoplix.shop/
- group: auth
  href: https://artifacts.apis.io/hoplix-com/security/hoplix-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hoplix-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hoplix.com
- group: docs
  title: ''
  type: Documentation
  url: https://hoplix.com/api/v1/documentation
- group: commercial
  title: ''
  type: Pricing
  url: https://hoplix.com/en/api-integration
created: '2026-11-05'
description: Hoplix is an Italian print‑on‑demand and dropshipping platform. Sellers, brands and creators put their designs on over 230 blank products such as t‑shirts, hoodies, mugs, bags and phone cases, sell them via their own store or marketplaces, and Hoplix prints and ships every order worldwide. The company provides a REST API (v1.1, OpenAPI 3.1) for catalog, campaigns and orders, including a test mode and an official remote MCP server for AI assistants.
image: https://hoplix.com/img/og-hoplix.png
json_schemas:
- name: CampaignInput
  property_count: 14
  slug: hoplix-com-campaign-input
- name: Campaign
  property_count: 8
  slug: hoplix-com-campaign
- name: CampaignSummary
  property_count: 9
  slug: hoplix-com-campaign-summary
- name: OrderInfo
  property_count: 9
  slug: hoplix-com-order-info
- name: OrderInput
  property_count: 6
  slug: hoplix-com-order-input
- name: Product
  property_count: 11
  slug: hoplix-com-product
jsonld:
- class_count: 13
  name: Hoplix Com Context
  property_count: 56
  slug: hoplix-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.hoplix.com requiring OAuth.
  name: Hoplix MCP Server
  slug: hoplix-com-mcp-yml
modified: '2026-11-11'
name: Hoplix
nav: Providers
network: true
overview: 'Hoplix publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Print-on-Demand API. Tagged areas include Company, Print on Demand, Dropshipping, E-Commerce, and Merchandise.


  The Hoplix catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Hoplix''s developer surface includes changelog, documentation, pricing, and 17 more developer resources.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Hoplix API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: hoplix-com-rules
score:
  band: thin
  composite: 37.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.9
  coverage:
    artifact_dirs: 22
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 20.3
    discoverability: 93.3
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - italy
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.9
  provenance:
    conformance: derived
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hoplix-com/hoplix-com-2026-12-08T215030.png
security:
- kind: domain-security
  name: Hoplix Domain Security
  slug: hoplix-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: hoplix-com-create-campaign
  slug: hoplix-com-create-campaign
  url: https://artifacts.apis.io/hoplix-com/skills/hoplix-com-create-campaign.md
- name: hoplix-com-create-order-and-check-status
  slug: hoplix-com-create-order-and-check-status
  url: https://artifacts.apis.io/hoplix-com/skills/hoplix-com-create-order-and-check-status.md
slug: hoplix-com
tags:
- Company
- Print on Demand
- Dropshipping
- E-Commerce
- Merchandise
website: https://hoplix.com
---
