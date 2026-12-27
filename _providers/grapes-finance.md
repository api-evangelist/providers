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
  score: 18.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Grapes Finance Agentic Access
  operation_count: 12
  slug: grapes-finance-agentic-access
  summary_line: 12 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.demo.grapesfinance.com
  baseurl_source: declared
  description: Beneficiary management for third-party payouts
  name: Grapes Finance Contacts API
  slug: grapes-finance-contacts-api
- baseURL: https://api.demo.grapesfinance.com
  baseurl_source: declared
  description: Identity verification for individuals and businesses
  name: Grapes Finance KYC API
  slug: grapes-finance-kyc-api
- baseURL: https://api.demo.grapesfinance.com
  baseurl_source: declared
  description: Fiat-to-stablecoin, stablecoin-to-fiat, and payout orders
  name: Grapes Finance Orders API
  slug: grapes-finance-orders-api
- baseURL: https://api.demo.grapesfinance.com
  baseurl_source: declared
  description: Vineyard Manager API for embedded client management
  name: Grapes Finance Organizations API
  slug: grapes-finance-organizations-api
- baseURL: https://api.demo.grapesfinance.com
  baseurl_source: declared
  description: Account management for users controlling Grapes wallets
  name: Grapes Finance Users API
  slug: grapes-finance-users-api
- baseURL: https://api.demo.grapesfinance.com
  baseurl_source: declared
  description: Custodial and non-custodial cryptocurrency wallet operations
  name: Grapes Finance Wallets API
  slug: grapes-finance-wallets-api
artifact_total: 22
collections:
- collection_type: open
  name: Grapes Finance Contacts API
  slug: open-grapes-finance-contacts-api
- collection_type: open
  name: Grapes Finance Contacts KYC API
  slug: open-grapes-finance-kyc-api
- collection_type: open
  name: Grapes Finance Contacts Orders API
  slug: open-grapes-finance-orders-api
- collection_type: open
  name: Grapes Finance Contacts Organizations API
  slug: open-grapes-finance-organizations-api
- collection_type: open
  name: Grapes Finance Contacts Users API
  slug: open-grapes-finance-users-api
- collection_type: open
  name: Grapes Finance Contacts Wallets API
  slug: open-grapes-finance-wallets-api
- collection_type: open
  name: Grapes Finance API
  slug: open-grapes-finance
common:
- group: other
  href: https://artifacts.apis.io/grapes-finance/capabilities/grapes-finance-capability-edges.yml
  title: Grapes Finance Business Capability Map
  type: CapabilityMap
  url: capabilities/grapes-finance-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/grapes-finance/plans/grapes-finance-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/grapes-finance-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/grapes-finance/rate-limits/grapes-finance-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/grapes-finance-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/grapes-finance/finops/grapes-finance-finops.yml
  title: ''
  type: FinOps
  url: finops/grapes-finance-finops.yml
- group: company
  title: ''
  type: Website
  url: https://grapesfinance.com
- group: agent
  href: https://artifacts.apis.io/grapes-finance/agentic-access/grapes-finance-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/grapes-finance-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/grapes-finance/security/grapes-finance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/grapes-finance-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/grapes-finance/authentication/grapes-finance-authentication.yml
  title: ''
  type: Authentication
  url: authentication/grapes-finance-authentication.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.grapesfinance.com/api-user-guide/
- group: docs
  href: https://artifacts.apis.io/grapes-finance/openapi/_original/grapes-finance-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/grapes-finance-openapi.yml
- group: docs
  href: https://artifacts.apis.io/grapes-finance/json-schema/grapes-finance-order-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/grapes-finance-order-schema.json
- group: design
  href: https://artifacts.apis.io/grapes-finance/json-ld/grapes-finance-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/grapes-finance-context.jsonld
- group: design
  href: https://artifacts.apis.io/grapes-finance/grapes-finance-rules.yml
  title: ''
  type: Rules
  url: grapes-finance-rules.yml
created: '2025-02-24'
description: Grapes is an all-in-one embedded stablecoin onramp and offramp solution that simplifies and streamlines financial transactions. The API enables businesses and developers to integrate fiat-to-stablecoin and stablecoin-to-fiat transactions into their applications, services, and platforms, including buying and selling stablecoins such as QCAD and USDC with CAD and USD across Ethereum, Algorand, and Stellar networks.
finops:
- has_sources: false
  method: generated
  name: Grapes Finance Finops
  primary_unit: request
  service_category: API
  slug: grapes-finance-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/grapes-finance.png
json_schemas:
- name: Grapes Finance Order
  property_count: 11
  slug: grapes-finance-order
jsonld:
- class_count: 10
  name: Grapes Finance Context
  property_count: 4
  slug: grapes-finance-context
layout: provider
modified: '2026-09-16'
name: Grapes Finance
nav: Providers
network: true
overview: 'Grapes Finance publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Contacts API, KYC API, Orders API, and 3 more. Tagged areas include Stablecoins, On-Ramp, Off-Ramp, Fiat, and Payments.


  The Grapes Finance catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Grapes Finance''s developer surface includes authentication, documentation, and 11 more developer resources.'
plans:
- name: Grapes Finance Plans Pricing
  plan_count: 3
  slug: grapes-finance-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 5
  name: Grapes Finance Rate Limits
  slug: grapes-finance-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Grapes Finance — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: grapes-finance-jsonschema-spectral-rules
score:
  band: emerging
  composite: 26.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 19.5
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.05
  coverage:
    artifact_dirs: 16
    catalog_earned: 54.3
    catalog_earned_first_party: 0.0
    catalog_gap: 60.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 54.6
    developer_ergonomics: 20.9
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 26.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/grapes-finance/grapes-finance-2026-06-20T182322.png
security:
- kind: authentication
  name: Grapes Finance Authentication
  slug: grapes-finance-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Grapes Finance Domain Security
  slug: grapes-finance-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: grapes-finance
tags:
- Stablecoins
- On-Ramp
- Off-Ramp
- Fiat
- Payments
- Cryptocurrency
- Embedded Finance
website: https://grapesfinance.com
---
