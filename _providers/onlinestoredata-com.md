---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: OnlineStoreData Agentic Access
  operation_count: 9
  slug: onlinestoredata-com-agentic-access
  summary_line: 9 operations · 1 acting
api_count: 1
apis:
- baseURL: https://www.onlinestoredata.com/api/v3
  baseurl_source: declared
  description: The Account API from OnlineStoreData, for account.
  name: OnlineStoreData Account API
  slug: onlinestoredata-com-account-api
- baseURL: https://www.onlinestoredata.com/api/v3
  baseurl_source: declared
  description: The Exports API from OnlineStoreData, for exports.
  name: OnlineStoreData Exports API
  slug: onlinestoredata-com-exports-api
- baseURL: https://www.onlinestoredata.com/api/v3
  baseurl_source: declared
  description: The Facets API from OnlineStoreData, for facets.
  name: OnlineStoreData Facets API
  slug: onlinestoredata-com-facets-api
- baseURL: https://www.onlinestoredata.com/api/v3
  baseurl_source: declared
  description: The Stores API from OnlineStoreData, for stores.
  name: OnlineStoreData Stores API
  slug: onlinestoredata-com-stores-api
- baseURL: https://www.onlinestoredata.com/api/v3
  baseurl_source: declared
  description: The Usage API from OnlineStoreData, for usage.
  name: OnlineStoreData Usage API
  slug: onlinestoredata-com-usage-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/onlinestoredata-com/agentic-access/onlinestoredata-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/onlinestoredata-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/onlinestoredata-com/plans/onlinestoredata-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/onlinestoredata-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/onlinestoredata-com/rules/onlinestoredata-com-rules.yml
  title: ''
  type: Spectral
  url: rules/onlinestoredata-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/onlinestoredata-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/onlinestoredata-com/conventions/onlinestoredata-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/onlinestoredata-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/onlinestoredata-com/conventions/onlinestoredata-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/onlinestoredata-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/onlinestoredata-com/errors/onlinestoredata-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/onlinestoredata-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/onlinestoredata-com/conformance/onlinestoredata-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/onlinestoredata-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/onlinestoredata-com/llms/onlinestoredata-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/onlinestoredata-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/onlinestoredata-com/well-known/onlinestoredata-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/onlinestoredata-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/onlinestoredata-com/hosts/onlinestoredata-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/onlinestoredata-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/onlinestoredata-com/vendors/onlinestoredata-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/onlinestoredata-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.onlinestoredata.com/shopify-stores/category/media
- group: auth
  href: https://artifacts.apis.io/onlinestoredata-com/authentication/onlinestoredata-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/onlinestoredata-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/onlinestoredata-com/security/onlinestoredata-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onlinestoredata-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.onlinestoredata.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.onlinestoredata.com/api
- group: commercial
  title: ''
  type: Pricing
  url: https://www.onlinestoredata.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.onlinestoredata.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.onlinestoredata.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.onlinestoredata.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.onlinestoredata.com/terms
created: '2026-12-21'
description: OnlineStoreData provides curated data on Shopify stores, offering searchable CSV and Parquet files that include store details, installed apps, themes, and geographic information. The service targets agencies, developers, and market researchers who need bulk access to Shopify storefront data for analysis, outreach, and competitive intelligence. It includes an API and MCP server for programmatic access, with documentation, pricing, and tools for store checking and app detection.
image: https://www.onlinestoredata.com/opengraph-image.png
layout: provider
modified: '2026-12-21'
name: OnlineStoreData
nav: Providers
network: true
overview: 'OnlineStoreData publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Account API, Exports API, Facets API, and 2 more. Tagged areas include Company, Data, Shopify, and E-Commerce.


  The OnlineStoreData catalog on APIs.io includes 1 Spectral governance ruleset.


  OnlineStoreData''s developer surface includes authentication, documentation, pricing, engineering blog, support, and 17 more developer resources.'
plans:
- name: OnlineStoreData Plans Pricing
  plan_count: 7
  slug: onlinestoredata-com-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: OnlineStoreData API Rules
  rule_count: 40
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 3
  slug: onlinestoredata-com-rules
score:
  band: thin
  composite: 38.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.68
  coverage:
    artifact_dirs: 18
    catalog_earned: 48.5
    catalog_earned_first_party: 12.0
    catalog_gap: 66.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 51.3
    developer_ergonomics: 34.2
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: OnlineStoreData Authentication
  slug: onlinestoredata-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: OnlineStoreData Domain Security
  slug: onlinestoredata-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: search-stores
  slug: onlinestoredata-com-search-stores
  url: https://artifacts.apis.io/onlinestoredata-com/skills/onlinestoredata-com-search-stores.md
slug: onlinestoredata-com
tags:
- Company
- Data
- Shopify
- E-Commerce
website: https://www.onlinestoredata.com
---
