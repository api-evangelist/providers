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
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: GiveRadar Agentic Access
  operation_count: 6
  slug: giveradar-com-agentic-access
  summary_line: 6 operations · 1 acting
api_count: 1
apis:
- baseURL: https://giveradar.com/api/v1
  baseurl_source: declared
  description: Detailed charity data
  name: GiveRadar Charities API
  slug: giveradar-com-charities-api
- baseURL: https://giveradar.com/api/v1
  baseurl_source: declared
  description: Platform-wide statistics
  name: GiveRadar Platform API
  slug: giveradar-com-platform-api
- baseURL: https://giveradar.com/api/v1
  baseurl_source: declared
  description: User reviews
  name: GiveRadar Reviews API
  slug: giveradar-com-reviews-api
- baseURL: https://giveradar.com/api/v1
  baseurl_source: declared
  description: Search and discover charities
  name: GiveRadar Search API
  slug: giveradar-com-search-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/giveradar-com/capabilities/giveradar-com-capability-edges.yml
  title: GiveRadar Business Capability Map
  type: CapabilityMap
  url: capabilities/giveradar-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/giveradar-com/agentic-access/giveradar-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/giveradar-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/giveradar-com/plans/giveradar-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/giveradar-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/giveradar-com/rules/giveradar-com-rules.yml
  title: ''
  type: Spectral
  url: rules/giveradar-com-rules.yml
- group: design
  href: https://artifacts.apis.io/giveradar-com/json-ld/giveradar-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/giveradar-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/giveradar-com/vocabulary/giveradar-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/giveradar-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/giveradar-com/data-model/giveradar-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/giveradar-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/giveradar-com/cli/giveradar-com-cli.yml
  title: ''
  type: CLI
  url: cli/giveradar-com-cli.yml
- group: design
  href: https://artifacts.apis.io/giveradar-com/errors/giveradar-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/giveradar-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/giveradar-com/conformance/giveradar-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/giveradar-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/giveradar-com/llms/giveradar-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/giveradar-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/giveradar-com/mcp/giveradar-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/giveradar-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/giveradar-com/well-known/giveradar-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/giveradar-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/giveradar-com/hosts/giveradar-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/giveradar-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/giveradar-com/vendors/giveradar-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/giveradar-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://giveradar.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://giveradar.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://giveradar.com/press/
- group: start
  title: ''
  type: Login
  url: https://giveradar.com/login/
- group: company
  title: ''
  type: Blog
  url: https://giveradar.com/blog/
- group: auth
  href: https://artifacts.apis.io/giveradar-com/authentication/giveradar-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/giveradar-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/giveradar-com/security/giveradar-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/giveradar-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://giveradar.com/
- group: docs
  title: ''
  type: Documentation
  url: https://giveradar.com/api/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://giveradar.com/api/openapi.yaml
- group: company
  title: ''
  type: Website
  url: https://giveradar.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://giveradar.com/.well-known/agent-skills/index.json
created: '2026-11-10'
description: GiveRadar is a free global charity search engine and data platform that aggregates information on over 7.9 million nonprofit organizations across more than 100 countries. It pulls data from official government registries, providing financials, leadership details, integrity assessments, and red flag detection to help donors and researchers evaluate charities. The service offers a public API for programmatic access to this dataset, enabling integration into apps, research tools, and due‑diligence workflows.
image: https://giveradar.com/static/img/og-image.png?v=2
json_schemas:
- name: CharityDetail
  property_count: 49
  slug: giveradar-com-charity-detail
- name: CharitySummary
  property_count: 8
  slug: giveradar-com-charity-summary
- name: Filing
  property_count: 9
  slug: giveradar-com-filing
- name: NewsArticle
  property_count: 5
  slug: giveradar-com-news-article
jsonld:
- class_count: 9
  name: Giveradar Com Context
  property_count: 71
  slug: giveradar-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at giveradar.com.
  name: GiveRadar MCP Server
  slug: giveradar-com-mcp-yml
modified: '2026-11-10'
name: GiveRadar
nav: Providers
network: true
overview: 'GiveRadar publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Charities API, Platform API, Reviews API, and 1 more. Tagged areas include Charity, Data, Non-Profit, and Global.


  The GiveRadar catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  GiveRadar''s developer surface includes CLI, engineering blog, authentication, documentation, API reference, and 22 more developer resources.'
plans:
- name: GiveRadar Plans Pricing
  plan_count: 3
  slug: giveradar-com-plans-pricing
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: GiveRadar API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: giveradar-com-rules
score:
  band: developing
  composite: 48.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.7
  coverage:
    artifact_dirs: 24
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 72.4
    developer_ergonomics: 45.8
    discoverability: 78.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - global
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/giveradar-com/giveradar-com-2026-12-08T212426.png
security:
- kind: authentication
  name: GiveRadar Authentication
  slug: giveradar-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: GiveRadar Domain Security
  slug: giveradar-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: giveradar-com
tags:
- Charity
- Data
- Non-Profit
- Global
website: https://giveradar.com/
---
