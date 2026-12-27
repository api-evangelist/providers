---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    markdown_negotiation: true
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.9
  scored_at: '2026-12-26'
api_count: 6
apis:
- baseURL: https://api.fragment.dev/graphql
  baseurl_source: declared
  description: Single GraphQL endpoint for defining a ledger Schema, creating Ledgers, posting balanced double-entry Ledger Entries, and reading balances and lines. All write mutations are idempotent via an idempote
  name: Fragment Ledger GraphQL API
  slug: fragment-ledger-graphql-api
- description: Define and version the ledger Schema - the chart of accounts, account types (asset, liability, income, expense), currency modes, and the ledger entry types your product posts. Stored with the storeSch
  name: Fragment Schema API
  slug: fragment-schema-api
- description: Create and query Ledgers from a stored Schema. A Ledger is an isolated database for tracking money for a use case, tenant, or environment, created with createLedger and read with the ledger query.
  name: Fragment Ledgers API
  slug: fragment-ledgers-api
- description: Post immutable, balanced double-entry Ledger Entries made of debit and credit lines against accounts. Uses addLedgerEntry with an idempotency key (ik), reverseLedgerEntry to correct posted entries, an
  name: Fragment Ledger Entries API
  slug: fragment-ledger-entries-api
- description: Read real-time balances and the underlying lines. Query overall ledger balances (getLedgerBalances), per-account balances (getLedgerAccountBalances), and the debit/credit lines behind an account (getL
  name: Fragment Balances API
  slug: fragment-balances-api
- description: Match ledger activity against external money movement. reconcileTx reconciles a transaction idempotently by transaction ID, while syncCustomAccounts and syncCustomTxs ingest external accounts and tran
  name: Fragment Reconciliation API
  slug: fragment-reconciliation-api
artifact_total: 12
collections:
- collection_type: open
  name: Fragment Ledger GraphQL API
  slug: open-fragment-dev
common:
- group: company
  title: ''
  type: Blog
  url: https://fragment.dev/blog
- group: auth
  href: https://artifacts.apis.io/fragment-dev/security/fragment-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fragment-dev-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fragment-dev
- group: company
  title: ''
  type: Website
  url: https://fragment.dev
- group: docs
  title: ''
  type: Documentation
  url: https://fragment.dev/docs
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.fragment.dev
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fragment.dev
- group: operate
  title: ''
  type: ChangeLog
  url: https://fragment.dev/changelog
- group: commercial
  href: https://artifacts.apis.io/fragment-dev/plans/fragment-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fragment-dev-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fragment-dev/rate-limits/fragment-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fragment-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fragment-dev/finops/fragment-dev-finops.yml
  title: ''
  type: FinOps
  url: finops/fragment-dev-finops.yml
created: '2026-07-01'
description: Fragment is a ledger API for engineering teams. It provides a real-time, double-entry ledger to track money movement, model balances, and reconcile against external systems (banks, processors, PSPs). The product is GraphQL-first - developers define a Schema (chart of accounts and entry types), create Ledgers, post immutable Ledger Entries composed of balanced debit/credit lines, and read balances and lines back through a single GraphQL endpoint. Every write mutation is idempotent.
finops:
- has_sources: true
  method: generated
  name: Fragment Finops
  primary_unit: ''
  service_category: Financial Infrastructure
  slug: fragment-dev-finops
  template: false
graphqls:
- description: Fragment (fragment.dev) is a ledger API for engineering teams. It provides a
  name: Fragment Ledger GraphQL API
  slug: fragment-dev-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fragment-dev.png
layout: provider
modified: '2026-10-06'
name: Fragment
nav: Providers
network: true
overview: 'Fragment is listed with 6 APIs on the [APIs.io](https://apis.io/) network, including Ledger GraphQL API, and 5 more. Tagged areas include Ledger, Double-Entry, Accounting, Fintech, and Payments.


  Fragment''s developer surface includes engineering blog, documentation, signup flow, changelog, and 7 more developer resources.'
plans:
- name: Fragment Plans Pricing
  plan_count: 3
  slug: fragment-dev-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 2
  name: Fragment Rate Limits
  slug: fragment-dev-rate-limits
score:
  band: emerging
  composite: 26.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.63
      facet: regulatory
      mean: 19.5
      score: 2.0
      weight: 0.15
    base: 28.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.08
  coverage:
    artifact_dirs: 11
    catalog_earned: 45.0
    catalog_earned_first_party: 0.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 40.2
    developer_ergonomics: 22.8
    discoverability: 78.6
    operational_transparency: 38.1
  previous_composite: 26.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 2.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fragment-dev/fragment-dev-2026-07-25T215118.png
security:
- kind: domain-security
  name: Fragment Domain Security
  slug: fragment-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: fragment-dev
tags:
- Ledger
- Double-Entry
- Accounting
- Fintech
- Payments
- Reconciliation
- GraphQL
- Balances
website: https://fragment.dev
---
