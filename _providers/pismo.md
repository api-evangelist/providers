---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Pismo Agentic Access
  operation_count: 22
  slug: pismo-agentic-access
  summary_line: 22 operations · 9 acting
api_count: 1
apis:
- baseURL: https://api.pismo.io
  baseurl_source: declared
  description: Core-banking account lifecycle and balances.
  name: Pismo Accounts API
  slug: pismo-accounts-api
- baseURL: https://api.pismo.io
  baseurl_source: declared
  description: Card-network authorizations and simulation.
  name: Pismo Authorizations API
  slug: pismo-authorizations-api
- baseURL: https://api.pismo.io
  baseurl_source: declared
  description: Card issuing and lifecycle.
  name: Pismo Cards API
  slug: pismo-cards-api
- baseURL: https://api.pismo.io
  baseurl_source: declared
  description: Customer registration and customer-account relationships.
  name: Pismo Customers API
  slug: pismo-customers-api
- baseURL: https://api.pismo.io
  baseurl_source: declared
  description: Client webhook registration for the Pismo event stream.
  name: Pismo Events API
  slug: pismo-events-api
- baseURL: https://api.pismo.io
  baseurl_source: declared
  description: Product program configuration.
  name: Pismo Programs API
  slug: pismo-programs-api
- baseURL: https://api.pismo.io
  baseurl_source: declared
  description: Account statements and statement transactions.
  name: Pismo Statements API
  slug: pismo-statements-api
- baseURL: https://api.pismo.io
  baseurl_source: declared
  description: Posted transactions and transaction shifts.
  name: Pismo Transactions API
  slug: pismo-transactions-api
artifact_total: 26
collections:
- collection_type: open
  name: Pismo Accounts API
  slug: open-pismo-accounts-api
- collection_type: open
  name: Pismo Accounts Authorizations API
  slug: open-pismo-authorizations-api
- collection_type: open
  name: Pismo Accounts Cards API
  slug: open-pismo-cards-api
- collection_type: open
  name: Pismo Accounts Customers API
  slug: open-pismo-customers-api
- collection_type: open
  name: Pismo Accounts Events API
  slug: open-pismo-events-api
- collection_type: open
  name: Pismo Accounts Programs API
  slug: open-pismo-programs-api
- collection_type: open
  name: Pismo Accounts Statements API
  slug: open-pismo-statements-api
- collection_type: open
  name: Pismo Accounts Transactions API
  slug: open-pismo-transactions-api
- collection_type: open
  name: Pismo API
  slug: open-pismo
common:
- group: other
  href: https://artifacts.apis.io/pismo/capabilities/pismo-capability-edges.yml
  title: Pismo Business Capability Map
  type: CapabilityMap
  url: capabilities/pismo-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/pismo/agentic-access/pismo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pismo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/pismo/security/pismo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pismo-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pismo/security/pismo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pismo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/pismo/authentication/pismo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pismo-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pismo/scopes/pismo-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/pismo-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pismo
- group: company
  title: ''
  type: Website
  url: https://www.pismo.io
- group: docs
  title: ''
  type: Documentation
  url: https://developers.pismo.io
- group: commercial
  href: https://artifacts.apis.io/pismo/plans/pismo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pismo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pismo/rate-limits/pismo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pismo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pismo/finops/pismo-finops.yml
  title: ''
  type: FinOps
  url: finops/pismo-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.pismo.io/blog/
created: '2026-06-21'
description: Pismo is a cloud-native issuer-processing and core-banking platform exposing REST APIs for accounts, customers, cards, authorizations, transactions, statements, and programs, plus an event stream (Kafka-backed, delivered via webhooks and cloud event buses). Acquired by Visa in January 2024, Pismo powers card issuing and digital banking for financial institutions across the Americas, Europe, and APAC.
finops:
- has_sources: true
  method: generated
  name: Pismo Finops
  primary_unit: ''
  service_category: Financial Services Platform
  slug: pismo-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pismo.png
layout: provider
modified: '2026-06-21'
name: Pismo
nav: Providers
network: true
overview: 'Pismo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Accounts API, Authorizations API, Cards API, and 5 more. Tagged areas include Banking, Card Issuing, Payments, Fintech, and Core Banking.


  The Pismo catalog on APIs.io includes 1 Spectral governance ruleset.


  Pismo''s developer surface includes authentication, documentation, engineering blog, and 10 more developer resources.'
plans:
- name: Pismo Plans Pricing
  plan_count: 1
  slug: pismo-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 4
  name: Pismo Rate Limits
  slug: pismo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Pismo API Rules
  rule_count: 63
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 2
  slug: pismo-rules
scopes:
- name: Pismo Scopes
  scope_count: 3
  slug: pismo-scopes
  summary_line: 3 scopes · clientCredentials
score:
  band: thin
  composite: 29.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.1
      facet: regulatory
      mean: 19.5
      score: 26.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.57
  coverage:
    artifact_dirs: 18
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 46.5
    developer_ergonomics: 31.4
    discoverability: 66.1
    operational_transparency: 16.7
  previous_composite: 29.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 26.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/pismo/pismo-2026-09-02T151328.png
security:
- kind: authentication
  name: Pismo Authentication
  slug: pismo-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Pismo Domain Security
  slug: pismo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Pismo Vulnerability Disclosure
  slug: pismo-vulnerability-disclosure
  summary_line: no policy recorded
slug: pismo
tags:
- Banking
- Card Issuing
- Payments
- Fintech
- Core Banking
- Cloud-Native
website: https://www.pismo.io
---
