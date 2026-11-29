---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: unknown
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.9
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: soldgraph-com Agentic Access
  operation_count: 22
  slug: soldgraph-com-agentic-access
  summary_line: 22 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.soldgraph.com/v1
  baseurl_source: declared
  description: The Account API from soldgraph-com — 1 operation(s) for account.
  name: soldgraph-com Account API
  slug: soldgraph-com-account-api
- baseURL: https://api.soldgraph.com/v1
  baseurl_source: declared
  description: The Batches API from soldgraph-com — 2 operation(s) for batches.
  name: soldgraph-com Batches API
  slug: soldgraph-com-batches-api
- baseURL: https://api.soldgraph.com/v1
  baseurl_source: declared
  description: The Depop API from soldgraph-com — 1 operation(s) for depop.
  name: soldgraph-com Depop API
  slug: soldgraph-com-depop-api
- baseURL: https://api.soldgraph.com/v1
  baseurl_source: declared
  description: The eBay API from soldgraph-com — 4 operation(s) for ebay.
  name: soldgraph-com eBay API
  slug: soldgraph-com-ebay-api
- baseURL: https://api.soldgraph.com/v1
  baseurl_source: declared
  description: The Facebook Marketplace API from soldgraph-com — 2 operation(s) for facebook marketplace.
  name: soldgraph-com Facebook Marketplace API
  slug: soldgraph-com-facebook-marketplace-api
- baseURL: https://api.soldgraph.com/v1
  baseurl_source: declared
  description: The Jobs API from soldgraph-com — 1 operation(s) for jobs.
  name: soldgraph-com Jobs API
  slug: soldgraph-com-jobs-api
- baseURL: https://api.soldgraph.com/v1
  baseurl_source: declared
  description: The Mercari API from soldgraph-com — 2 operation(s) for mercari.
  name: soldgraph-com Mercari API
  slug: soldgraph-com-mercari-api
- baseURL: https://api.soldgraph.com/v1
  baseurl_source: declared
  description: The OfferUp API from soldgraph-com — 2 operation(s) for offerup.
  name: soldgraph-com Offer Up API
  slug: soldgraph-com-offerup-api
- baseURL: https://api.soldgraph.com/v1
  baseurl_source: declared
  description: The Poshmark API from soldgraph-com — 2 operation(s) for poshmark.
  name: soldgraph-com Poshmark API
  slug: soldgraph-com-poshmark-api
- baseURL: https://api.soldgraph.com/v1
  baseurl_source: declared
  description: The TCGplayer API from soldgraph-com — 2 operation(s) for tcgplayer.
  name: soldgraph-com TC Gplayer API
  slug: soldgraph-com-tcgplayer-api
- baseURL: https://api.soldgraph.com/v1
  baseurl_source: declared
  description: The Vinted API from soldgraph-com — 2 operation(s) for vinted.
  name: soldgraph-com Vinted API
  slug: soldgraph-com-vinted-api
- baseURL: https://api.soldgraph.com/v1
  baseurl_source: declared
  description: The Whatnot API from soldgraph-com — 1 operation(s) for whatnot.
  name: soldgraph-com Whatnot API
  slug: soldgraph-com-whatnot-api
artifact_total: 34
common:
- group: agent
  href: https://artifacts.apis.io/soldgraph-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/soldgraph-com/agentic-access/soldgraph-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/soldgraph-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/soldgraph-com/rate-limits/soldgraph-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/soldgraph-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/soldgraph-com/rules/soldgraph-com-rules.yml
  title: ''
  type: Spectral
  url: rules/soldgraph-com-rules.yml
- group: design
  href: https://artifacts.apis.io/soldgraph-com/json-ld/soldgraph-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/soldgraph-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/soldgraph-com/vocabulary/soldgraph-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/soldgraph-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/soldgraph-com/data-model/soldgraph-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/soldgraph-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/soldgraph-com/conventions/soldgraph-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/soldgraph-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/soldgraph-com/conventions/soldgraph-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/soldgraph-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/soldgraph-com/authentication/soldgraph-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/soldgraph-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/soldgraph-com/lifecycle/soldgraph-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/soldgraph-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/soldgraph-com/errors/soldgraph-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/soldgraph-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/soldgraph-com/conformance/soldgraph-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/soldgraph-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/soldgraph-com/llms/soldgraph-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/soldgraph-com-llms.txt
- group: build
  href: https://artifacts.apis.io/soldgraph-com/mcp/soldgraph-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/soldgraph-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/soldgraph-com/mcp/soldgraph-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/soldgraph-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/soldgraph-com/hosts/soldgraph-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/soldgraph-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/soldgraph-com/vendors/soldgraph-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/soldgraph-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://soldgraph.com/status
- group: commercial
  title: ''
  type: Pricing
  url: https://soldgraph.com/docs/guides/pricing-feature
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/soldgraph
- group: auth
  href: https://artifacts.apis.io/soldgraph-com/security/soldgraph-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/soldgraph-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://soldgraph.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://soldgraph.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://soldgraph.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://soldgraph.com/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://soldgraph.com/docs/api/overview
- group: start
  title: ''
  type: SignUp
  url: https://soldgraph.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://soldgraph.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://soldgraph.com/privacy
- group: commercial
  href: https://artifacts.apis.io/soldgraph-com/terms/soldgraph-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/soldgraph-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/soldgraph-com/privacy/soldgraph-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/soldgraph-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/soldgraph-com/eligibility/soldgraph-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/soldgraph-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/soldgraph-com/data-license/soldgraph-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/soldgraph-com-data-license.yml
created: '2026-10-31'
description: Soldgraph provides a resale data API that aggregates sold and active listings from major marketplaces such as eBay, Poshmark, Mercari, Depop, Whatnot, OfferUp, Facebook Marketplace, Vinted, and also includes TCGplayer card price data. The service scrapes publicly available listing pages, offering JSON endpoints without requiring user authentication to the source marketplaces. It targets developers building market analysis, price tracking, and inventory tools, delivering up-to-date pricing and sales information across multiple regions and categories.
image: https://soldgraph.com/opengraph-image.jpg
json_schemas:
- name: Batch
  property_count: 6
  slug: soldgraph-com-batch
- name: DepopListingsJob
  property_count: 7
  slug: soldgraph-com-depop-listings-job
- name: EbayListingsJob
  property_count: 7
  slug: soldgraph-com-ebay-listings-job
- name: EbaySoldJob
  property_count: 7
  slug: soldgraph-com-ebay-sold-job
- name: FacebookListingsJob
  property_count: 7
  slug: soldgraph-com-facebook-listings-job
- name: MercariListingsJob
  property_count: 7
  slug: soldgraph-com-mercari-listings-job
- name: OfferupListingsJob
  property_count: 7
  slug: soldgraph-com-offerup-listings-job
- name: PoshmarkListingsJob
  property_count: 7
  slug: soldgraph-com-poshmark-listings-job
- name: TcgplayerSalesJob
  property_count: 7
  slug: soldgraph-com-tcgplayer-sales-job
- name: TcgplayerSearchJob
  property_count: 7
  slug: soldgraph-com-tcgplayer-search-job
- name: Usage
  property_count: 8
  slug: soldgraph-com-usage
- name: VintedItemJob
  property_count: 7
  slug: soldgraph-com-vinted-item-job
- name: VintedListingsJob
  property_count: 7
  slug: soldgraph-com-vinted-listings-job
- name: WhatnotListingsJob
  property_count: 7
  slug: soldgraph-com-whatnot-listings-job
jsonld:
- class_count: 52
  name: Soldgraph Com Context
  property_count: 115
  slug: soldgraph-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.soldgraph.com.
  name: soldgraph-com MCP Server
  slug: soldgraph-com-mcp-yml
modified: '2026-10-31'
name: soldgraph-com
nav: Providers
network: true
overview: 'soldgraph-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Account API, Batches API, Depop API, and 9 more. Tagged areas include Company, Resale, Marketplace, Pricing, and Data.


  The soldgraph-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  soldgraph-com''s developer surface includes authentication, pricing, documentation, getting-started guide, API reference, signup flow, and 28 more developer resources.'
random_paper: 2
rate_limits:
- limit_count: 6
  name: soldgraph-com Rate Limits
  slug: soldgraph-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 60
  extends:
  - spectral:oas
  name: soldgraph-com API Rules
  rule_count: 19
  severity_counts:
    error: 17
    hint: 0
    info: 1
    warn: 1
  slug: soldgraph-com-rules
scopes:
- name: soldgraph-com Scopes
  scope_count: 0
  slug: soldgraph-com-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 58.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.99
      facet: regulatory
      mean: 15.1
      score: 28.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.43
  coverage:
    artifact_dirs: 37
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 76.5
    developer_ergonomics: 56.4
    discoverability: 75.0
    operational_transparency: 52.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.4
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/soldgraph-com/soldgraph-com-2026-11-03T143508.png
security:
- kind: authentication
  name: soldgraph-com Authentication
  slug: soldgraph-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: soldgraph-com Domain Security
  slug: soldgraph-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: soldgraph-com
tags:
- Company
- Resale
- Marketplace
- Pricing
- Data
website: https://soldgraph.com/
---
