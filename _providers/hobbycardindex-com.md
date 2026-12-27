---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Hobby Card Index Agentic Access
  operation_count: 31
  slug: hobbycardindex-com-agentic-access
  summary_line: 31 operations · 9 acting
api_count: 1
apis:
- baseURL: https://hobbycardindex.com
  baseurl_source: declared
  description: Daily per-category price files.
  name: Hobby Card Index bulk files API
  slug: hobbycardindex-com-bulk-files-api
- baseURL: https://hobbycardindex.com
  baseurl_source: declared
  description: Sets and the ids the other endpoints take.
  name: Hobby Card Index Catalog API
  slug: hobbycardindex-com-catalog-api
- baseURL: https://hobbycardindex.com
  baseurl_source: declared
  description: The key owner's own collection.
  name: Hobby Card Index Collection API
  slug: hobbycardindex-com-collection-api
- baseURL: https://hobbycardindex.com
  baseurl_source: declared
  description: Market movers, category statistics, the market indexes and the market summary.
  name: Hobby Card Index Market API
  slug: hobbycardindex-com-market-api
- baseURL: https://hobbycardindex.com
  baseurl_source: declared
  description: The Model Context Protocol server for AI assistants.
  name: Hobby Card Index MCP API
  slug: hobbycardindex-com-mcp-api
- baseURL: https://hobbycardindex.com
  baseurl_source: declared
  description: Current prices by grade, search, and daily price history.
  name: Hobby Card Index Prices API
  slug: hobbycardindex-com-prices-api
- baseURL: https://hobbycardindex.com
  baseurl_source: declared
  description: Verified sold-sale records and active listings.
  name: Hobby Card Index Sales API
  slug: hobbycardindex-com-sales-api
- baseURL: https://hobbycardindex.com
  baseurl_source: declared
  description: Card identification from a photo (commercial plans).
  name: Hobby Card Index Scan API
  slug: hobbycardindex-com-scan-api
- baseURL: https://hobbycardindex.com
  baseurl_source: declared
  description: Cert lookups and population reports.
  name: Hobby Card Index slabs and certs API
  slug: hobbycardindex-com-slabs-and-certs-api
- baseURL: https://hobbycardindex.com
  baseurl_source: declared
  description: The key's plan, limits and usage.
  name: Hobby Card Index Usage API
  slug: hobbycardindex-com-usage-api
- baseURL: https://hobbycardindex.com
  baseurl_source: declared
  description: Follow cards, sets or categories and get the daily price changes.
  name: Hobby Card Index watch list and webhooks API
  slug: hobbycardindex-com-watch-list-and-webhooks-api
artifact_total: 25
common:
- group: other
  href: https://artifacts.apis.io/hobbycardindex-com/capabilities/hobbycardindex-com-capability-edges.yml
  title: Hobby Card Index Business Capability Map
  type: CapabilityMap
  url: capabilities/hobbycardindex-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/hobbycardindex-com/agentic-access/hobbycardindex-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hobbycardindex-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/hobbycardindex-com/plans/hobbycardindex-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hobbycardindex-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hobbycardindex-com/rules/hobbycardindex-com-rules.yml
  title: ''
  type: Spectral
  url: rules/hobbycardindex-com-rules.yml
- group: design
  href: https://artifacts.apis.io/hobbycardindex-com/json-ld/hobbycardindex-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hobbycardindex-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/hobbycardindex-com/vocabulary/hobbycardindex-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hobbycardindex-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/hobbycardindex-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hobbycardindex-com/data-model/hobbycardindex-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hobbycardindex-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/hobbycardindex-com/errors/hobbycardindex-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hobbycardindex-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hobbycardindex-com/conformance/hobbycardindex-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hobbycardindex-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hobbycardindex-com/llms/hobbycardindex-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hobbycardindex-com-llms.txt
- group: other
  href: https://artifacts.apis.io/hobbycardindex-com/hosts/hobbycardindex-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hobbycardindex-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/hobbycardindex-com/vendors/hobbycardindex-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hobbycardindex-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://hobbycardindex.com/about/security/
- group: operate
  title: ''
  type: Roadmap
  url: https://hobbycardindex.com/roadmap/
- group: company
  title: ''
  type: Newsroom
  url: https://hobbycardindex.com/newsroom
- group: auth
  href: https://artifacts.apis.io/hobbycardindex-com/authentication/hobbycardindex-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hobbycardindex-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/hobbycardindex-com/security/hobbycardindex-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hobbycardindex-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hobbycardindex.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://hobbycardindex.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://hobbycardindex.com/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://hobbycardindex.com/guides/
- group: operate
  title: ''
  type: Support
  url: https://hobbycardindex.com/help-center/
- group: company
  title: ''
  type: Blog
  url: https://hobbycardindex.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hobbycardindex.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hobbycardindex.com/terms/
created: '2026-11-11'
description: Hobby Card Index is an independently owned sports and trading card pricing and research platform covering sports cards, Pokémon, Magic, and Yu‑Gi‑Oh. It provides market‑intelligence, pricing data, and collection management tools for collectors and dealers. Founded in 2025 by Sean, the service aggregates sold‑listings, grading data, and population reports, offering transparent, non‑affiliated analytics without ties to grading services or marketplaces.
image: https://hobbycardindex.com/og-image.png?v=3
json_schemas:
- name: BulkManifest
  property_count: 5
  slug: hobbycardindex-com-bulk-manifest
- name: MarketIndexHistory
  property_count: 4
  slug: hobbycardindex-com-market-index-history
- name: MarketIndex
  property_count: 10
  slug: hobbycardindex-com-market-index
- name: MarketSummary
  property_count: 9
  slug: hobbycardindex-com-market-summary
- name: ScanResponse
  property_count: 10
  slug: hobbycardindex-com-scan-response
- name: Usage
  property_count: 0
  slug: hobbycardindex-com-usage
jsonld:
- class_count: 47
  name: Hobbycardindex Com Context
  property_count: 163
  slug: hobbycardindex-com-context
layout: provider
modified: '2026-11-11'
name: Hobby Card Index
nav: Providers
network: true
overview: 'Hobby Card Index publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including bulk files API, Catalog API, Collection API, and 8 more. Tagged areas include Cards, Pricing, Sports, Collectibles, and Trading.


  The Hobby Card Index catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Hobby Card Index''s developer surface includes authentication, API reference, getting-started guide, support, engineering blog, and 21 more developer resources.'
plans:
- name: Hobby Card Index Plans Pricing
  plan_count: 1
  slug: hobbycardindex-com-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 119
  extends:
  - spectral:oas
  name: Hobby Card Index API Rules
  rule_count: 78
  severity_counts:
    error: 64
    hint: 0
    info: 4
    warn: 10
  slug: hobbycardindex-com-rules
score:
  band: developing
  composite: 46.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.7
      facet: regulatory
      mean: 19.5
      score: 24.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.93
  coverage:
    artifact_dirs: 24
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 73.9
    developer_ergonomics: 48.3
    discoverability: 75.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 24.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Hobby Card Index Authentication
  slug: hobbycardindex-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Hobby Card Index Domain Security
  slug: hobbycardindex-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: hobbycardindex-com-scan-card-with-feedback
  slug: hobbycardindex-com-scan-card-with-feedback
  url: https://artifacts.apis.io/hobbycardindex-com/skills/hobbycardindex-com-scan-card-with-feedback.md
- name: hobbycardindex-com-watchlist-and-webhooks-setup
  slug: hobbycardindex-com-watchlist-and-webhooks-setup
  url: https://artifacts.apis.io/hobbycardindex-com/skills/hobbycardindex-com-watchlist-and-webhooks-setup.md
slug: hobbycardindex-com
tags:
- Cards
- Pricing
- Sports
- Collectibles
- Trading
website: https://hobbycardindex.com/
---
