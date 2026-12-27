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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
    openapi_examples: verified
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
  score: 28.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Smile.io Agentic Access
  operation_count: 14
  slug: smile-io-agentic-access
  summary_line: 14 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.smile.io/v1
  baseurl_source: declared
  description: Record custom customer activities that can earn points.
  name: Smile.io Activities API
  slug: smile-io-activities-api
- baseURL: https://api.smile.io/v1
  baseurl_source: declared
  description: Create or update a customer from an external system identity.
  name: Smile.io Customer Identities API
  slug: smile-io-customer-identities-api
- baseURL: https://api.smile.io/v1
  baseurl_source: declared
  description: Loyalty program members and their point balances and state.
  name: Smile.io Customers API
  slug: smile-io-customers-api
- baseURL: https://api.smile.io/v1
  baseurl_source: declared
  description: Rules that define how customers earn points.
  name: Smile.io Earning Rules API
  slug: smile-io-earning-rules-api
- baseURL: https://api.smile.io/v1
  baseurl_source: declared
  description: Redeemable products a customer can purchase with points.
  name: Smile.io Points Products API
  slug: smile-io-points-products-api
- baseURL: https://api.smile.io/v1
  baseurl_source: declared
  description: Program-level points configuration (currency name, ratios).
  name: Smile.io Points Settings API
  slug: smile-io-points-settings-api
- baseURL: https://api.smile.io/v1
  baseurl_source: declared
  description: Point balance changes - earn, redeem, adjust - for a customer.
  name: Smile.io Points Transactions API
  slug: smile-io-points-transactions-api
- baseURL: https://api.smile.io/v1
  baseurl_source: declared
  description: Fulfillment records for rewards a customer has redeemed.
  name: Smile.io Reward Fulfillments API
  slug: smile-io-reward-fulfillments-api
- baseURL: https://api.smile.io/v1
  baseurl_source: declared
  description: VIP program tiers and their thresholds and perks.
  name: Smile.io VIP Tiers API
  slug: smile-io-vip-tiers-api
artifact_total: 26
collections:
- collection_type: open
  name: Smile.io REST Activities API
  slug: open-smile-io-activities-api
- collection_type: open
  name: Smile.io REST Activities Customer Identities API
  slug: open-smile-io-customer-identities-api
- collection_type: open
  name: Smile.io REST Activities Customers API
  slug: open-smile-io-customers-api
- collection_type: open
  name: Smile.io REST Activities Earning Rules API
  slug: open-smile-io-earning-rules-api
- collection_type: open
  name: Smile.io REST Activities Points Products API
  slug: open-smile-io-points-products-api
- collection_type: open
  name: Smile.io REST Activities Points Settings API
  slug: open-smile-io-points-settings-api
- collection_type: open
  name: Smile.io REST Activities Points Transactions API
  slug: open-smile-io-points-transactions-api
- collection_type: open
  name: Smile.io REST Activities Reward Fulfillments API
  slug: open-smile-io-reward-fulfillments-api
- collection_type: open
  name: Smile.io REST Activities VIP Tiers API
  slug: open-smile-io-vip-tiers-api
- collection_type: open
  name: Smile.io REST API
  slug: open-smile-io
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.smile.io/rss/
- group: other
  href: https://artifacts.apis.io/smile-io/capabilities/smile-io-capability-edges.yml
  title: Smile.io Business Capability Map
  type: CapabilityMap
  url: capabilities/smile-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/smile-io/agentic-access/smile-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/smile-io-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/smile-io/security/smile-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smile-io-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/smile-io/authentication/smile-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/smile-io-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/smile-rewards
- group: company
  title: ''
  type: Website
  url: https://smile.io
- group: docs
  title: ''
  type: Documentation
  url: https://dev.smile.io/api/introduction
- group: commercial
  href: https://artifacts.apis.io/smile-io/plans/smile-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/smile-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/smile-io/rate-limits/smile-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/smile-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/smile-io/finops/smile-io-finops.yml
  title: ''
  type: FinOps
  url: finops/smile-io-finops.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://smile.io/.well-known/agent-skills/index.json
created: '2026-07-10'
description: Smile.io is a loyalty, rewards, and referrals platform for e-commerce brands (widely used on Shopify). Merchants run points programs, referral programs, and VIP tiers, and integrate them programmatically through the Smile.io REST API (base https://api.smile.io/v1). The REST API exposes customers and customer identities, points transactions and settings, points products and purchases, earning rules, rewards and reward fulfillments, VIP tiers, and custom activities. It uses resource-oriented URLs, returns JSON, and is authenticated with an HTTP Bearer token (a merchant API key or an app OAuth access token). REST API access is gated to the Plus and Enterprise plans.
finops:
- has_sources: true
  method: generated
  name: Smile.io Finops
  primary_unit: ''
  service_category: Marketing and Loyalty
  slug: smile-io-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/smile-io.png
layout: provider
modified: '2026-10-06'
name: Smile.io
nav: Providers
network: true
overview: 'Smile.io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Activities API, Customer Identities API, Customers API, and 6 more. Tagged areas include Loyalty, Rewards, Referrals, E-Commerce, and Points.


  The Smile.io catalog on APIs.io includes 1 Spectral governance ruleset.


  Smile.io''s developer surface includes authentication, documentation, and 10 more developer resources.'
plans:
- name: Smile.io Plans Pricing
  plan_count: 6
  slug: smile-io-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 3
  name: Smile.io Rate Limits
  slug: smile-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Smile.io API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: smile-io-rules
score:
  band: thin
  composite: 33.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 32.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.3
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 58.0
    developer_ergonomics: 35.3
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 33.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/smile-io/smile-io-2026-09-02T155946.png
security:
- kind: authentication
  name: Smile.io Authentication
  slug: smile-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Smile.io Domain Security
  slug: smile-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: smile-io
tags:
- Loyalty
- Rewards
- Referrals
- E-Commerce
- Points
- Customer Retention
- Shopify
- Loyalty & Incentives
website: https://smile.io
---
