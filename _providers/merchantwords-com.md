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
    agent_skills: documented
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
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.4
  scored_at: '2026-12-26'
api_count: 3
apis:
- baseURL: https://api.merchantwords.com/v2
  baseurl_source: declared
  description: The Account API from MerchantWords — 1 operation(s) for account.
  name: MerchantWords Account API
  slug: merchantwords-com-account-api
- baseURL: https://api.merchantwords.com/v2
  baseurl_source: declared
  description: The Asin API from MerchantWords — 1 operation(s) for asin.
  name: MerchantWords Asin API
  slug: merchantwords-com-asin-api
- baseURL: https://api.merchantwords.com/v2
  baseurl_source: declared
  description: The Bulk Asins API from MerchantWords — 1 operation(s) for bulk asins.
  name: MerchantWords Bulk Asins API
  slug: merchantwords-com-bulk-asins-api
- baseURL: https://api.merchantwords.com/v2
  baseurl_source: declared
  description: The Bulk Keywords API from MerchantWords — 1 operation(s) for bulk keywords.
  name: MerchantWords Bulk Keywords API
  slug: merchantwords-com-bulk-keywords-api
- baseURL: https://api.merchantwords.com/v2
  baseurl_source: declared
  description: The Keyword API from MerchantWords — 1 operation(s) for keyword.
  name: MerchantWords Keyword API
  slug: merchantwords-com-keyword-api
- baseURL: https://api.merchantwords.com/v2
  baseurl_source: declared
  description: The Keyword Search API from MerchantWords — 1 operation(s) for keyword search.
  name: MerchantWords Keyword Search API
  slug: merchantwords-com-keyword-search-api
- baseURL: https://api.merchantwords.com/v2
  baseurl_source: declared
  description: The Markets API from MerchantWords — 1 operation(s) for markets.
  name: MerchantWords Markets API
  slug: merchantwords-com-markets-api
- baseURL: https://api.merchantwords.com/v2
  baseurl_source: declared
  description: The Ranked Keywords API from MerchantWords — 1 operation(s) for ranked keywords.
  name: MerchantWords Ranked Keywords API
  slug: merchantwords-com-ranked-keywords-api
- baseURL: https://api.merchantwords.com/v2
  baseurl_source: declared
  description: The Related Keywords API from MerchantWords — 1 operation(s) for related keywords.
  name: MerchantWords Related Keywords API
  slug: merchantwords-com-related-keywords-api
- baseURL: https://api.merchantwords.com/v2
  baseurl_source: declared
  description: The Serp API from MerchantWords — 1 operation(s) for serp.
  name: MerchantWords Serp API
  slug: merchantwords-com-serp-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/merchantwords-com/capabilities/merchantwords-com-capability-edges.yml
  title: MerchantWords Business Capability Map
  type: CapabilityMap
  url: capabilities/merchantwords-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/merchantwords-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/merchantwords-com/mcp/merchantwords-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/merchantwords-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/merchantwords-com/hosts/merchantwords-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/merchantwords-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/merchantwords-com/vendors/merchantwords-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/merchantwords-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/merchantwords-com/security/merchantwords-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/merchantwords-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.merchantwords.com/
created: '2026-11-18'
description: MerchantWords provides Amazon keyword research tools and data services. Founded in 2012, the company collects billions of search terms across multiple Amazon marketplaces, helping over 200,000 businesses optimize product listings, advertising campaigns, and market research. Their platform offers keyword discovery, reverse ASIN lookup, trend tracking, and an API for programmatic access to Amazon search data.
layout: provider
mcp_servers:
- description: Remote MCP server at api.merchantwords.com.
  name: MerchantWords MCP Server
  slug: merchantwords-com-mcp-yml
modified: '2026-11-18'
name: MerchantWords
nav: Providers
network: true
overview: MerchantWords publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Account API, Asin API, Bulk Asins API, and 7 more. Tagged areas include E-Commerce, Amazon, Keyword Research, Data Analytics, and Software-as-a-Service.
random_paper: 13
score:
  band: emerging
  composite: 21.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 24.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.55
  coverage:
    artifact_dirs: 11
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 64.4
    developer_ergonomics: 6.3
    discoverability: 70.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.6
  provenance:
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/merchantwords-com/merchantwords-com-2026-12-08T230803.png
security:
- kind: domain-security
  name: MerchantWords Domain Security
  slug: merchantwords-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: merchantwords-com-search
  slug: merchantwords-com-search
  url: https://artifacts.apis.io/merchantwords-com/skills/merchantwords-com-search.md
slug: merchantwords-com
tags:
- E-Commerce
- Amazon
- Keyword Research
- Data Analytics
- Software-as-a-Service
website: https://www.merchantwords.com/
---
