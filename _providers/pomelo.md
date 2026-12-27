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
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Pomelo Agentic Access
  operation_count: 20
  slug: pomelo-agentic-access
  summary_line: 20 operations · 9 acting
api_count: 1
apis:
- baseURL: https://api.pomelo.la
  baseurl_source: declared
  description: OAuth 2.0 client-credentials token issuance.
  name: Pomelo Authentication API
  slug: pomelo-authentication-api
- baseURL: https://api.pomelo.la
  baseurl_source: declared
  description: Card account balances, activities, and movements.
  name: Pomelo Card Accounts API
  slug: pomelo-card-accounts-api
- baseURL: https://api.pomelo.la
  baseurl_source: declared
  description: Issuing and lifecycle of physical and virtual cards.
  name: Pomelo Cards API
  slug: pomelo-cards-api
- baseURL: https://api.pomelo.la
  baseurl_source: declared
  description: Processed transactions, summaries, and history.
  name: Pomelo Transactions API
  slug: pomelo-transactions-api
- baseURL: https://api.pomelo.la
  baseurl_source: declared
  description: Money movement and settlements across card accounts.
  name: Pomelo Transfers API
  slug: pomelo-transfers-api
- baseURL: https://api.pomelo.la
  baseurl_source: declared
  description: Cardholder records and KYC/KYB identity verification.
  name: Pomelo Users API
  slug: pomelo-users-api
artifact_total: 21
collections:
- collection_type: open
  name: Pomelo Authentication API
  slug: open-pomelo-authentication-api
- collection_type: open
  name: Pomelo Authentication Card Accounts API
  slug: open-pomelo-card-accounts-api
- collection_type: open
  name: Pomelo Authentication Cards API
  slug: open-pomelo-cards-api
- collection_type: open
  name: Pomelo Authentication Transactions API
  slug: open-pomelo-transactions-api
- collection_type: open
  name: Pomelo Authentication Transfers API
  slug: open-pomelo-transfers-api
- collection_type: open
  name: Pomelo Authentication Users API
  slug: open-pomelo-users-api
- collection_type: open
  name: Pomelo API
  slug: open-pomelo
common:
- group: other
  href: https://artifacts.apis.io/pomelo/capabilities/pomelo-capability-edges.yml
  title: Pomelo Business Capability Map
  type: CapabilityMap
  url: capabilities/pomelo-capability-edges.yml
- group: company
  title: ''
  type: Blog
  url: https://www.pomelo.la/blog
- group: agent
  href: https://artifacts.apis.io/pomelo/agentic-access/pomelo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pomelo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/pomelo/security/pomelo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pomelo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/pomelo/authentication/pomelo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pomelo-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pomelo/scopes/pomelo-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/pomelo-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pomelo-la
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pomelo-la
- group: company
  title: ''
  type: Website
  url: https://www.pomelo.la
- group: docs
  title: ''
  type: Documentation
  url: https://developers.pomelo.la
- group: commercial
  href: https://artifacts.apis.io/pomelo/plans/pomelo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pomelo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pomelo/rate-limits/pomelo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pomelo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pomelo/finops/pomelo-finops.yml
  title: ''
  type: FinOps
  url: finops/pomelo-finops.yml
created: '2026-06-21'
description: Pomelo (pomelo.la) is a Latin American card-issuing and embedded-finance platform. Its REST API lets fintechs and enterprises onboard users (KYC/KYB), issue physical and virtual cards, manage card accounts and balances, process and query transactions, move money with transfers and settlements, and authorize transactions in real time over a synchronous authorization webhook.
finops:
- has_sources: true
  method: generated
  name: Pomelo Finops
  primary_unit: ''
  service_category: Financial Services
  slug: pomelo-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pomelo.png
layout: provider
modified: '2026-10-06'
name: Pomelo
nav: Providers
network: true
overview: 'Pomelo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Authentication API, Card Accounts API, Cards API, and 3 more. Tagged areas include Fintech, Card Issuing, Embedded Finance, Payments, and Latin America.


  The Pomelo catalog on APIs.io includes 1 Spectral governance ruleset.


  Pomelo''s developer surface includes engineering blog, authentication, documentation, and 10 more developer resources.'
plans:
- name: Pomelo Plans Pricing
  plan_count: 2
  slug: pomelo-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 5
  name: Pomelo Rate Limits
  slug: pomelo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Pomelo API Rules
  rule_count: 61
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 2
  slug: pomelo-rules
scopes:
- name: Pomelo Scopes
  scope_count: 0
  slug: pomelo-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: thin
  composite: 29.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 19.5
      score: 15.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.05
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
    contract_quality: 50.8
    developer_ergonomics: 31.4
    discoverability: 73.2
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 29.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 15.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/pomelo/pomelo-2026-09-02T151717.png
security:
- kind: authentication
  name: Pomelo Authentication
  slug: pomelo-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Pomelo Domain Security
  slug: pomelo-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: pomelo
tags:
- Fintech
- Card Issuing
- Embedded Finance
- Payments
- Latin America
website: https://www.pomelo.la
---
