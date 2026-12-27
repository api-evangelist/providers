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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 1
  name: LoyaltyLion Agentic Access
  operation_count: 15
  slug: loyaltylion-agentic-access
  summary_line: 15 operations · 9 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.loyaltylion.com/v2
  baseurl_source: declared
  description: Customer activities recorded against loyalty rules to award points.
  name: LoyaltyLion Activities API
  slug: loyaltylion-activities-api
- baseURL: https://api.loyaltylion.com/v2
  baseurl_source: declared
  description: Loyalty customer profiles, points balances, tiers, and referrals.
  name: LoyaltyLion Customers API
  slug: loyaltylion-customers-api
- baseURL: https://api.loyaltylion.com/v2
  baseurl_source: declared
  description: Manual point adjustments and immutable point transactions.
  name: LoyaltyLion Points API
  slug: loyaltylion-points-api
- baseURL: https://api.loyaltylion.com/v2
  baseurl_source: declared
  description: Claiming and refunding rewards on behalf of a customer.
  name: LoyaltyLion Redemptions API
  slug: loyaltylion-redemptions-api
- baseURL: https://api.loyaltylion.com/v2
  baseurl_source: declared
  description: Rewards a customer can claim and program reward catalog controls.
  name: LoyaltyLion Rewards API
  slug: loyaltylion-rewards-api
- baseURL: https://api.loyaltylion.com/v2
  baseurl_source: declared
  description: Identity and diagnostic endpoints.
  name: LoyaltyLion Utility API
  slug: loyaltylion-utility-api
artifact_total: 37
asyncapis:
- description: ''
  name: Loyaltylion Webhooks
  slug: loyaltylion-webhooks
collections:
- collection_type: open
  name: LoyaltyLion Activities API
  slug: open-loyaltylion-activities-api
- collection_type: open
  name: LoyaltyLion Activities Customers API
  slug: open-loyaltylion-customers-api
- collection_type: open
  name: LoyaltyLion Activities Points API
  slug: open-loyaltylion-points-api
- collection_type: open
  name: LoyaltyLion Activities Redemptions API
  slug: open-loyaltylion-redemptions-api
- collection_type: open
  name: LoyaltyLion Activities Rewards API
  slug: open-loyaltylion-rewards-api
- collection_type: open
  name: LoyaltyLion Activities Utility API
  slug: open-loyaltylion-utility-api
- collection_type: open
  name: LoyaltyLion API
  slug: open-loyaltylion
common:
- group: design
  href: https://artifacts.apis.io/loyaltylion/rules/loyaltylion-rules.yml
  title: ''
  type: Spectral
  url: rules/loyaltylion-rules.yml
- group: design
  href: https://artifacts.apis.io/loyaltylion/json-ld/loyaltylion-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/loyaltylion-context.jsonld
- group: design
  href: https://artifacts.apis.io/loyaltylion/vocabulary/loyaltylion-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/loyaltylion-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/loyaltylion/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/loyaltylion/asyncapi/loyaltylion-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/loyaltylion-webhooks.yml
- group: design
  href: https://artifacts.apis.io/loyaltylion/data-model/loyaltylion-data-model.yml
  title: ''
  type: DataModel
  url: data-model/loyaltylion-data-model.yml
- group: operate
  href: https://artifacts.apis.io/loyaltylion/changelog/loyaltylion-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/loyaltylion-changelog.yml
- group: design
  href: https://artifacts.apis.io/loyaltylion/conventions/loyaltylion-conventions.yml
  title: ''
  type: Conventions
  url: conventions/loyaltylion-conventions.yml
- group: design
  href: https://artifacts.apis.io/loyaltylion/errors/loyaltylion-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/loyaltylion-problem-types.yml
- group: design
  href: https://artifacts.apis.io/loyaltylion/conformance/loyaltylion-conformance.yml
  title: ''
  type: Conformance
  url: conformance/loyaltylion-conformance.yml
- group: agent
  href: https://artifacts.apis.io/loyaltylion/llms/loyaltylion-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/loyaltylion-llms.txt
- group: other
  href: https://artifacts.apis.io/loyaltylion/a2a/loyaltylion-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/loyaltylion-a2a.yml
- group: agent
  href: https://artifacts.apis.io/loyaltylion/mcp/loyaltylion-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/loyaltylion-mcp.yml
- group: agent
  href: https://artifacts.apis.io/loyaltylion/well-known/loyaltylion-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/loyaltylion-well-known.yml
- group: other
  href: https://artifacts.apis.io/loyaltylion/hosts/loyaltylion-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/loyaltylion-hosts.yml
- group: build
  href: https://artifacts.apis.io/loyaltylion/integrations/loyaltylion-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/loyaltylion-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/loyaltylion/vendors/loyaltylion-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/loyaltylion-vendors.yml
- group: build
  href: https://artifacts.apis.io/loyaltylion/packages/loyaltylion-packages.yml
  title: ''
  type: SDKs
  url: packages/loyaltylion-packages.yml
- group: build
  href: https://artifacts.apis.io/loyaltylion/packages/loyaltylion-packages.yml
  title: ''
  type: Packages
  url: packages/loyaltylion-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://loyaltylion.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://help.loyaltylion.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.loyaltylion.com
- group: auth
  title: ''
  type: Security
  url: https://loyaltylion.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://loyaltylion.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://loyaltylion.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.loyaltylion.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.loyaltylion.com/sdk/webviews/advanced/setup
- group: docs
  title: ''
  type: APIReference
  url: https://developers.loyaltylion.com/llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/loyaltylion
- group: company
  title: ''
  type: Blog
  url: https://loyaltylion.com/blog
- group: other
  href: https://artifacts.apis.io/loyaltylion/capabilities/loyaltylion-capability-edges.yml
  title: LoyaltyLion Business Capability Map
  type: X-CapabilityMap
  url: capabilities/loyaltylion-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/loyaltylion/agentic-access/loyaltylion-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/loyaltylion-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/loyaltylion/security/loyaltylion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/loyaltylion-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/loyaltylion/authentication/loyaltylion-authentication.yml
  title: ''
  type: Authentication
  url: authentication/loyaltylion-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/loyaltylion
- group: company
  title: ''
  type: Website
  url: https://loyaltylion.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.loyaltylion.com
- group: commercial
  href: https://artifacts.apis.io/loyaltylion/plans/loyaltylion-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/loyaltylion-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/loyaltylion/rate-limits/loyaltylion-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/loyaltylion-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/loyaltylion/finops/loyaltylion-finops.yml
  title: ''
  type: FinOps
  url: finops/loyaltylion-finops.yml
coverage:
  checked: '2026-12-21'
  detail: Documentation is served via Mintlify SPA requiring JavaScript rendering.
  evidence:
  - status: 200
    url: https://developers.loyaltylion.com/api-reference/introduction.md
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-10'
description: LoyaltyLion is an e-commerce loyalty and rewards platform for Shopify, BigCommerce, and custom storefronts, letting merchants run points, referrals, VIP tiers, and reward programs. Its v2 REST API (base https://api.loyaltylion.com/v2) is split into an Admin API for moving data in and out of LoyaltyLion - retrieving customers and transactions, tracking orders, and adjusting points - and a Headless API for building custom shopper-facing loyalty experiences in web, mobile, and POS apps. Requests authenticate with a Program API key passed as a Bearer token (with scoped access), or the deprecated token/secret pair over HTTP Basic auth. All endpoints share a 20 requests-per-second rate limit.
finops:
- has_sources: true
  method: generated
  name: LoyaltyLion Finops
  primary_unit: ''
  service_category: Marketing and Loyalty
  slug: loyaltylion-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/loyaltylion.png
json_schemas:
- name: ActivityInput
  property_count: 9
  slug: loyaltylion-activity-input
- name: Activity
  property_count: 8
  slug: loyaltylion-activity
- name: ActivityUpdate
  property_count: 1
  slug: loyaltylion-activity-update
- name: ClaimedReward
  property_count: 6
  slug: loyaltylion-claimed-reward
- name: Cursors
  property_count: 2
  slug: loyaltylion-cursors
- name: CustomerInput
  property_count: 2
  slug: loyaltylion-customer-input
- name: Customer
  property_count: 10
  slug: loyaltylion-customer
- name: PointsAdjustment
  property_count: 2
  slug: loyaltylion-points-adjustment
- name: RedeemRewardInput
  property_count: 6
  slug: loyaltylion-redeem-reward-input
- name: Reward
  property_count: 5
  slug: loyaltylion-reward
- name: Transaction
  property_count: 6
  slug: loyaltylion-transaction
jsonld:
- class_count: 12
  name: Loyaltylion Context
  property_count: 36
  slug: loyaltylion-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.loyaltylion.com over HTTP.
  name: LoyaltyLion MCP Server
  slug: loyaltylion
modified: '2026-10-06'
name: LoyaltyLion
nav: Providers
network: true
overview: 'LoyaltyLion publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Activities API, Customers API, Points API, and 3 more. Tagged areas include Loyalty, Rewards, E-Commerce, Points, and Shopify.


  The LoyaltyLion catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  LoyaltyLion''s developer surface includes changelog, support, pricing, getting-started guide, API reference, engineering blog, authentication, and 33 more developer resources.'
plans:
- name: LoyaltyLion Plans Pricing
  plan_count: 4
  slug: loyaltylion-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 2
  name: LoyaltyLion Rate Limits
  slug: loyaltylion-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: LoyaltyLion API Rules
  rule_count: 63
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 1
  slug: loyaltylion-rules
score:
  band: developing
  composite: 44.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.67
  coverage:
    artifact_dirs: 34
    catalog_earned: 67.8
    catalog_earned_first_party: 0.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 18.0
  facets:
    access_clarity: 42.6
    contract_governance: 35.6
    contract_quality: 21.5
    developer_ergonomics: 55.2
    discoverability: 75.0
    operational_transparency: 54.8
  previous_composite: 26.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/loyaltylion/loyaltylion-2026-07-25T225628.png
security:
- kind: authentication
  name: LoyaltyLion Authentication
  slug: loyaltylion-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: LoyaltyLion Domain Security
  slug: loyaltylion-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: loyaltylion-manage-activities
  slug: loyaltylion-manage-activities
  url: https://artifacts.apis.io/loyaltylion/skills/loyaltylion-manage-activities.md
- name: loyaltylion-points-add-and-view
  slug: loyaltylion-points-add-and-view
  url: https://artifacts.apis.io/loyaltylion/skills/loyaltylion-points-add-and-view.md
- name: loyaltylion-redeem-and-refund-reward
  slug: loyaltylion-redeem-and-refund-reward
  url: https://artifacts.apis.io/loyaltylion/skills/loyaltylion-redeem-and-refund-reward.md
slug: loyaltylion
tags:
- Loyalty
- Rewards
- E-Commerce
- Points
- Shopify
- Retention
- Loyalty & Incentives
website: https://loyaltylion.com
---
