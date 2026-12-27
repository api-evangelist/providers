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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: three_quarters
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
  score: 26.3
  scored_at: '2026-12-26'
api_count: 7
apis:
- baseURL: https://api.swan.io/live-partner/graphql
  baseurl_source: declared
  description: Create and manage bank accounts and their account holders through the GraphQL Partner API - open accounts, read balances and status, and access the IBAN and BIC distributed to each account. Queries in
  name: Swan Accounts API
  slug: swan-io-accounts-api
- baseURL: https://api.swan.io/live-partner/graphql
  baseurl_source: declared
  description: Bind users to accounts and manage their permissions. Mutations include addAccountMemberships (add up to 200 memberships with a single consent), bindAccountMembership, suspendAccountMembership, and res
  name: Swan Account Memberships API
  slug: swan-io-account-memberships-api
- baseURL: https://api.swan.io/live-partner/graphql
  baseurl_source: declared
  description: Issue and manage virtual and physical payment cards attached to account memberships. The addCards mutation adds up to 200 cards (including physical printing) with a single consent; further mutations a
  name: Swan Cards API
  slug: swan-io-cards-api
- baseURL: https://api.swan.io/live-partner/graphql
  baseurl_source: declared
  description: Initiate and track SEPA payments. The initiateCreditTransfers mutation sends SEPA Credit Transfers, including SEPA Instant Credit Transfers via the isInstant flag; direct-debit mutations set up mandat
  name: Swan Payments API
  slug: swan-io-payments-api
- baseURL: https://api.swan.io/live-partner/graphql
  baseurl_source: declared
  description: 'Read the transaction ledger for an account - list and filter transactions through Relay-style connections, inspect their status (Pending, Booked, Rejected, Canceled), amounts, counterparties, and the '
  name: Swan Transactions API
  slug: swan-io-transactions-api
- baseURL: https://api.swan.io/live-unauthenticated/graphql
  baseurl_source: declared
  description: Onboard individual and company account holders before they have a session. Started against the Unauthenticated GraphQL endpoint, onboarding mutations create and update an onboarding, attach supporting
  name: Swan Onboarding API
  slug: swan-io-onboarding-api
- baseURL: https://api.swan.io/live-partner/graphql
  baseurl_source: declared
  description: 'Read users and drive Swan''s strong-customer-authentication consent flow. Sensitive mutations (adding memberships, issuing cards, initiating payments) return a consent that the user must approve via a '
  name: Swan Users and Consents API
  slug: swan-io-users-consents-api
artifact_total: 14
collections:
- collection_type: open
  name: Swan Partner API (GraphQL)
  slug: open-swan-io
common:
- group: auth
  href: https://artifacts.apis.io/swan-io/security/swan-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swan-io-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/swan-io/authentication/swan-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/swan-io-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/swan-io
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/swanio
- group: company
  title: ''
  type: Website
  url: https://www.swan.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.swan.io
- group: commercial
  href: https://artifacts.apis.io/swan-io/plans/swan-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/swan-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/swan-io/rate-limits/swan-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/swan-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/swan-io/finops/swan-io-finops.yml
  title: ''
  type: FinOps
  url: finops/swan-io-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.swan.io/blog
created: '2026-07-12'
description: Swan is a European embedded-banking / Banking-as-a-Service (BaaS) platform, headquartered in France, that lets companies embed accounts, IBANs, cards, and SEPA payments into their own products. Swan holds an Electronic Money Institution (EMI) license and exposes a single GraphQL API covering accounts, account holders, account memberships, IBAN management, card issuing, transactions, SEPA credit transfers and direct debits, digital onboarding, users, and consents. Integrations are backend-only, authenticated with OAuth2 (client credentials for server-to-server and authorization code for user access tokens) and scoped to a partner Project, with separate Sandbox and Live environments.
finops:
- has_sources: true
  method: generated
  name: Swan Finops
  primary_unit: ''
  service_category: Financial Services
  slug: swan-io-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/swan-io.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.swan.io over HTTP; 2 tools listed.
  name: Swan MCP Server
  slug: swan-io
modified: '2026-07-12'
name: Swan
nav: Providers
network: true
overview: 'Swan is listed with 7 APIs on the [APIs.io](https://apis.io/) network, including Accounts API, Account Memberships API, Cards API, and 4 more. Tagged areas include Embedded Banking, Banking as a Service, Payments, Account, and Cards.


  Swan''s developer surface includes authentication, documentation, engineering blog, and 7 more developer resources.'
plans:
- name: Swan Plans Pricing
  plan_count: 2
  slug: swan-io-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 1
  name: Swan Rate Limits
  slug: swan-io-rate-limits
score:
  band: emerging
  composite: 24.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.01
      facet: regulatory
      mean: 19.5
      score: 6.1
      weight: 0.15
    base: 26.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.35
  coverage:
    artifact_dirs: 13
    catalog_earned: 44.0
    catalog_earned_first_party: 0.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 40.2
    developer_ergonomics: 34.4
    discoverability: 73.3
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 24.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 6.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/swan-io/swan-io-2026-09-02T161336.png
security:
- kind: authentication
  name: Swan Authentication
  slug: swan-io-authentication
  summary_line: oauth2/http · 3 schemes
- kind: domain-security
  name: Swan Domain Security
  slug: swan-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: swan-io
tags:
- Embedded Banking
- Banking as a Service
- Payments
- Account
- Cards
- IBAN
- SEPA
- Europe
- France
- Fintech
- GraphQL
- Embedded Finance
website: https://www.swan.io
---
