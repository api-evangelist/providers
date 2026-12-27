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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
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
  score: 22.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 1
  name: Quiltt Agentic Access
  operation_count: 15
  slug: quiltt-agentic-access
  summary_line: 15 operations · 8 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Single GraphQL endpoint for reading an end-user's unified financial data - Profile, Connections, Accounts, Balances, Account Owners and Numbers, Transactions, Investment Holdings, and Statements - aut
  name: Quiltt GraphQL Data API
  slug: quiltt-graphql-data-api
- baseURL: https://api.quiltt.io/v1/graphql
  baseurl_source: declared
  description: Manage a Profile's aggregator Connections.
  name: Quiltt Connections API
  slug: quiltt-connections-api
- baseURL: https://api.quiltt.io/v1/graphql
  baseurl_source: declared
  description: Manage end-user Profiles.
  name: Quiltt Profiles API
  slug: quiltt-profiles-api
- baseURL: https://api.quiltt.io/v1/graphql
  baseurl_source: declared
  description: Issue, verify, and revoke Profile-scoped session tokens.
  name: Quiltt Session Tokens API
  slug: quiltt-session-tokens-api
- baseURL: https://api.quiltt.io/v1/graphql
  baseurl_source: declared
  description: Manage webhook subscriptions for real-time events.
  name: Quiltt Webhooks API
  slug: quiltt-webhooks-api
artifact_total: 18
collections:
- collection_type: open
  name: Quiltt Admin & Auth REST Connections API
  slug: open-quiltt-connections-api
- collection_type: open
  name: Quiltt Admin & Auth REST Connections Profiles API
  slug: open-quiltt-profiles-api
- collection_type: open
  name: Quiltt Admin & Auth REST Connections Session Tokens API
  slug: open-quiltt-session-tokens-api
- collection_type: open
  name: Quiltt Admin & Auth REST Connections Webhooks API
  slug: open-quiltt-webhooks-api
- collection_type: open
  name: Quiltt Admin & Auth REST API
  slug: open-quiltt
common:
- group: other
  href: https://artifacts.apis.io/quiltt/capabilities/quiltt-capability-edges.yml
  title: Quiltt Business Capability Map
  type: CapabilityMap
  url: capabilities/quiltt-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/quiltt/agentic-access/quiltt-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/quiltt-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/quiltt/security/quiltt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quiltt-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/quiltt/authentication/quiltt-authentication.yml
  title: ''
  type: Authentication
  url: authentication/quiltt-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/quiltt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/quiltt
- group: company
  title: ''
  type: Website
  url: https://www.quiltt.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.quiltt.dev
- group: commercial
  href: https://artifacts.apis.io/quiltt/plans/quiltt-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/quiltt-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/quiltt/rate-limits/quiltt-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/quiltt-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/quiltt/finops/quiltt-finops.yml
  title: ''
  type: FinOps
  url: finops/quiltt-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.quiltt.io/blog
created: '2026-07-01'
description: Quiltt is a fintech data platform and abstraction layer over open-banking aggregators like Plaid, MX, and Finicity. It exposes a unified GraphQL API for reading end-user financial data (profiles, connections, accounts, balances, transactions, investment holdings, statements) plus a REST Admin/Auth API for profiles, connections, session tokens, and webhooks, and an embeddable Connector UI for account linking.
finops:
- has_sources: true
  method: generated
  name: Quiltt Finops
  primary_unit: ''
  service_category: Financial Data and Open Banking
  slug: quiltt-finops
  template: false
graphqls:
- description: 'Quiltt is a fintech data platform that unifies open-banking aggregators (Plaid, MX, Finicity) behind a single GraphQL API. Clients query an end-user''s Profile to read Connections, Accounts, Balances, '
  name: Quiltt GraphQL Data API
  slug: quiltt-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/quiltt.png
layout: provider
modified: '2026-07-01'
name: Quiltt
nav: Providers
network: true
overview: 'Quiltt publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Connections API, Profiles API, Session Tokens API, and 2 more. Tagged areas include Fintech, Open Banking, Financial Data, Aggregation, and GraphQL.


  The Quiltt catalog on APIs.io includes 1 Spectral governance ruleset.


  Quiltt''s developer surface includes authentication, documentation, engineering blog, and 9 more developer resources.'
plans:
- name: Quiltt Plans Pricing
  plan_count: 3
  slug: quiltt-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 4
  name: Quiltt Rate Limits
  slug: quiltt-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Quiltt API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: quiltt-rules
score:
  band: thin
  composite: 29.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.84
      facet: regulatory
      mean: 20.4
      score: 8.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.42
  coverage:
    artifact_dirs: 18
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 56.6
    developer_ergonomics: 30.2
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 29.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/quiltt/quiltt-2026-09-02T152701.png
security:
- kind: authentication
  name: Quiltt Authentication
  slug: quiltt-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Quiltt Domain Security
  slug: quiltt-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: quiltt
tags:
- Fintech
- Open Banking
- Financial Data
- Aggregation
- GraphQL
website: https://www.quiltt.io/
---
