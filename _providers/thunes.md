---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Thunes Agentic Access
  operation_count: 34
  slug: thunes-agentic-access
  summary_line: 34 operations · 10 acting
api_count: 1
apis:
- description: Real-time cross-border money transfer to bank accounts, mobile wallets, cash pickup, and cards.
  name: Thunes Money Transfer API
  slug: thunes-money-transfer-api
- description: Accept payments globally via local methods, mobile money and bank transfers.
  name: Thunes Collection API
  slug: thunes-collection-api
- baseURL: https://api.thunes.com
  baseurl_source: declared
  description: The Account Management API from Thunes — 7 operation(s) for account management.
  name: Thunes Account Management API
  slug: thunes-account-management-api
- baseURL: https://api.thunes.com
  baseurl_source: declared
  description: The Connectivity API from Thunes — 1 operation(s) for connectivity.
  name: Thunes Connectivity API
  slug: thunes-connectivity-api
- baseURL: https://api.thunes.com
  baseurl_source: declared
  description: The Credit Parties API from Thunes — 2 operation(s) for credit parties.
  name: Thunes Credit Parties API
  slug: thunes-credit-parties-api
- baseURL: https://api.thunes.com
  baseurl_source: declared
  description: The Discovery API from Thunes — 6 operation(s) for discovery.
  name: Thunes Discovery API
  slug: thunes-discovery-api
- baseURL: https://api.thunes.com
  baseurl_source: declared
  description: The Quotations API from Thunes — 3 operation(s) for quotations.
  name: Thunes Quotations API
  slug: thunes-quotations-api
- baseURL: https://api.thunes.com
  baseurl_source: declared
  description: The Simulation API from Thunes — 3 operation(s) for simulation.
  name: Thunes Simulation API
  slug: thunes-simulation-api
- baseURL: https://api.thunes.com
  baseurl_source: declared
  description: The Transactions API from Thunes — 10 operation(s) for transactions.
  name: Thunes Transactions API
  slug: thunes-transactions-api
artifact_total: 24
collections:
- collection_type: open
  name: Thunes Money Transfer Account Management API
  slug: open-thunes-account-management-api
- collection_type: open
  name: Thunes Money Transfer Account Management Connectivity API
  slug: open-thunes-connectivity-api
- collection_type: open
  name: Thunes Money Transfer Account Management Credit Parties API
  slug: open-thunes-credit-parties-api
- collection_type: open
  name: Thunes Money Transfer Account Management Discovery API
  slug: open-thunes-discovery-api
- collection_type: open
  name: Thunes Money Transfer Account Management Quotations API
  slug: open-thunes-quotations-api
- collection_type: open
  name: Thunes Money Transfer Account Management Simulation API
  slug: open-thunes-simulation-api
- collection_type: open
  name: Thunes Money Transfer Account Management Transactions API
  slug: open-thunes-transactions-api
- collection_type: open
  name: Thunes Money Transfer API
  slug: open-thunes
common:
- group: other
  href: https://artifacts.apis.io/thunes/capabilities/thunes-capability-edges.yml
  title: Thunes Business Capability Map
  type: CapabilityMap
  url: capabilities/thunes-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/thunes/agentic-access/thunes-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/thunes-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/thunes/security/thunes-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thunes-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/thunes/authentication/thunes-authentication.yml
  title: ''
  type: Authentication
  url: authentication/thunes-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/thunespayments
- group: company
  title: ''
  type: Website
  url: https://www.thunes.com/
- group: commercial
  href: https://artifacts.apis.io/thunes/plans/thunes-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/thunes-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/thunes/rate-limits/thunes-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/thunes-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/thunes/finops/thunes-finops.yml
  title: ''
  type: FinOps
  url: finops/thunes-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.thunes.com/llms.txt
created: '2026-05-08'
description: Thunes is a global cross-border payments network reaching 80+ countries via mobile wallets, bank accounts, cards, and cash. Powers send-money, accept-money, and direct-to-card flows.
finops:
- has_sources: true
  method: generated
  name: Thunes Finops
  primary_unit: ''
  service_category: Fintech
  slug: thunes-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/thunes.png
layout: provider
modified: '2026-05-08'
name: Thunes
nav: Providers
network: true
overview: 'Thunes publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Account Management API, Connectivity API, Credit Parties API, and 6 more. Tagged areas include Fintech, Cross-Border, Payments, Foreign Exchange, and Mobile Money.


  The Thunes catalog on APIs.io includes 1 Spectral governance ruleset.


  Thunes'' developer surface includes authentication and 9 more developer resources.'
plans:
- name: Thunes Plans Pricing
  plan_count: 1
  slug: thunes-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 1
  name: Thunes Rate Limits
  slug: thunes-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Thunes API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: thunes-rules
score:
  band: emerging
  composite: 26.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 19.5
      score: 8.1
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 25.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.09
  coverage:
    artifact_dirs: 16
    catalog_earned: 40.5
    catalog_earned_first_party: 0.0
    catalog_gap: 74.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 48.0
    developer_ergonomics: 20.9
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 26.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/thunes/thunes-2026-10-11T194533.png
security:
- kind: authentication
  name: Thunes Authentication
  slug: thunes-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Thunes Domain Security
  slug: thunes-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: thunes
tags:
- Fintech
- Cross-Border
- Payments
- Foreign Exchange
- Mobile Money
- Cross-Border Payments
website: https://www.thunes.com/
---
