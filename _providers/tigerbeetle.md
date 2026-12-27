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
  band: human-only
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: Client-library operations for managing 128-byte double-entry accounts - create_accounts (establish immutable accounts on a ledger with debit/credit constraint flags), lookup_accounts (fetch accounts b
  name: TigerBeetle Accounts API
  slug: tigerbeetle-accounts-api
- description: Client-library operations for moving funds between accounts as immutable 128-byte double-entry transfers - create_transfers (single-phase, plus two-phase pending / post-pending / void-pending transfer
  name: TigerBeetle Transfers API
  slug: tigerbeetle-transfers-api
- description: The get_account_balances operation returns the historical balances of an account over time (for accounts created with the history flag), each a point-in-time AccountBalance record of pending and poste
  name: TigerBeetle Account Balances API
  slug: tigerbeetle-account-balances-api
- description: 'Query surface for retrieving the transfers and balances tied to a single account. The get_account_transfers operation takes an AccountFilter (account_id, timestamp range, limit, direction, and flags) '
  name: TigerBeetle Account Filter Queries API
  slug: tigerbeetle-account-filter-queries-api
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/tigerbeetle/security/tigerbeetle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tigerbeetle-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tigerbeetle
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tigerbeetle
- group: company
  title: ''
  type: Website
  url: https://tigerbeetle.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tigerbeetle.com/
- group: commercial
  href: https://artifacts.apis.io/tigerbeetle/plans/tigerbeetle-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tigerbeetle-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/tigerbeetle/finops/tigerbeetle-finops.yml
  title: ''
  type: FinOps
  url: finops/tigerbeetle-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://tigerbeetle.com/blog/atom.xml
created: '2026-07-02'
description: TigerBeetle is an open-source (Apache 2.0) distributed financial accounting and transactions database, purpose-built for high-throughput, mission-critical double-entry bookkeeping and online transaction processing (OLTP). It is NOT an HTTP/REST API and ships no OpenAPI - the database is accessed over a custom binary wire protocol on TCP (default port 3000) via official client libraries for .NET, Go, Java, Node.js, Python, Ruby, and Rust. The "API" is the set of client operations - create_accounts, create_transfers, lookup_accounts, lookup_transfers, get_account_transfers, get_account_balances, query_accounts, and query_transfers - that use fixed-size, cache-line-aligned structs for zero-deserialization performance. TigerBeetle is self-hostable; a fully managed service is also offered to select enterprise partners via sales@tigerbeetle.com.
finops:
- has_sources: true
  method: generated
  name: TigerBeetle Finops
  primary_unit: ''
  service_category: Databases
  slug: tigerbeetle-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tigerbeetle.png
layout: provider
modified: '2026-07-02'
name: TigerBeetle
nav: Providers
network: true
overview: 'TigerBeetle is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Accounting, Transaction, Database, and Double-Entry.


  TigerBeetle''s developer surface includes documentation, engineering blog, and 6 more developer resources.'
plans:
- name: TigerBeetle Plans Pricing
  plan_count: 2
  slug: tigerbeetle-plans-pricing
random_paper: 4
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 11.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.68
  coverage:
    artifact_dirs: 7
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 62.5
    operational_transparency: 4.8
  previous_composite: 9.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tigerbeetle/tigerbeetle-2026-09-02T163740.png
security:
- kind: domain-security
  name: TigerBeetle Domain Security
  slug: tigerbeetle-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tigerbeetle
tags:
- Finance
- Accounting
- Transaction
- Database
- Double-Entry
- Ledger
- OLTP
- Distributed
- Open Source
- Binary Protocol
website: https://tigerbeetle.com/
---
