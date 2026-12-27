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
    agent_skills: documented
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 0
  name: Open Loyalty Agentic Access
  operation_count: 36
  slug: open-loyalty-agentic-access
  summary_line: 36 operations · 21 acting
api_count: 1
apis:
- baseURL: https://your-instance.openloyalty.io/api
  baseurl_source: declared
  description: Authentication and token issuance.
  name: Open Loyalty Authorization API
  slug: open-loyalty-authorization-api
- baseURL: https://your-instance.openloyalty.io/api
  baseurl_source: declared
  description: Rules that define how members earn points.
  name: Open Loyalty Earning Rules API
  slug: open-loyalty-earning-rules-api
- baseURL: https://your-instance.openloyalty.io/api
  baseurl_source: declared
  description: Loyalty members (customers).
  name: Open Loyalty Members API
  slug: open-loyalty-members-api
- baseURL: https://your-instance.openloyalty.io/api
  baseurl_source: declared
  description: Points transfers - the loyalty points ledger.
  name: Open Loyalty Points API
  slug: open-loyalty-points-api
- baseURL: https://your-instance.openloyalty.io/api
  baseurl_source: declared
  description: Reward campaigns, coupons, and redemption.
  name: Open Loyalty Rewards API
  slug: open-loyalty-rewards-api
- baseURL: https://your-instance.openloyalty.io/api
  baseurl_source: declared
  description: Levels (loyalty tiers).
  name: Open Loyalty Tiers API
  slug: open-loyalty-tiers-api
- baseURL: https://your-instance.openloyalty.io/api
  baseurl_source: declared
  description: Purchase transactions and points accrual.
  name: Open Loyalty Transactions API
  slug: open-loyalty-transactions-api
artifact_total: 34
asyncapis:
- description: ''
  name: Open Loyalty Webhooks
  slug: open-loyalty-webhooks
collections:
- collection_type: open
  name: Open Loyalty REST Authorization API
  slug: open-open-loyalty-authorization-api
- collection_type: open
  name: Open Loyalty REST Authorization Earning Rules API
  slug: open-open-loyalty-earning-rules-api
- collection_type: open
  name: Open Loyalty REST Authorization Members API
  slug: open-open-loyalty-members-api
- collection_type: open
  name: Open Loyalty REST Authorization Points API
  slug: open-open-loyalty-points-api
- collection_type: open
  name: Open Loyalty REST Authorization Rewards API
  slug: open-open-loyalty-rewards-api
- collection_type: open
  name: Open Loyalty REST Authorization Tiers API
  slug: open-open-loyalty-tiers-api
- collection_type: open
  name: Open Loyalty REST Authorization Transactions API
  slug: open-open-loyalty-transactions-api
- collection_type: open
  name: Open Loyalty REST API
  slug: open-open-loyalty
common:
- group: design
  href: https://artifacts.apis.io/open-loyalty/rules/open-loyalty-rules.yml
  title: ''
  type: Spectral
  url: rules/open-loyalty-rules.yml
- group: design
  href: https://artifacts.apis.io/open-loyalty/json-ld/open-loyalty-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/open-loyalty-context.jsonld
- group: design
  href: https://artifacts.apis.io/open-loyalty/vocabulary/open-loyalty-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/open-loyalty-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/open-loyalty/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/open-loyalty/asyncapi/open-loyalty-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/open-loyalty-webhooks.yml
- group: design
  href: https://artifacts.apis.io/open-loyalty/data-model/open-loyalty-data-model.yml
  title: ''
  type: DataModel
  url: data-model/open-loyalty-data-model.yml
- group: operate
  href: https://artifacts.apis.io/open-loyalty/changelog/open-loyalty-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/open-loyalty-changelog.yml
- group: design
  href: https://artifacts.apis.io/open-loyalty/conformance/open-loyalty-conformance.yml
  title: ''
  type: Conformance
  url: conformance/open-loyalty-conformance.yml
- group: agent
  href: https://artifacts.apis.io/open-loyalty/llms/open-loyalty-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/open-loyalty-llms.txt
- group: agent
  href: https://artifacts.apis.io/open-loyalty/well-known/open-loyalty-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/open-loyalty-well-known.yml
- group: other
  href: https://artifacts.apis.io/open-loyalty/hosts/open-loyalty-hosts.yml
  title: ''
  type: Hosts
  url: hosts/open-loyalty-hosts.yml
- group: build
  href: https://artifacts.apis.io/open-loyalty/integrations/open-loyalty-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/open-loyalty-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/open-loyalty/vendors/open-loyalty-vendors.yml
  title: ''
  type: Vendors
  url: vendors/open-loyalty-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://help.openloyalty.io/integrations-and-data-exchange/webhooks
- group: operate
  title: ''
  type: Support
  url: https://help.openloyalty.io/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.openloyalty.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.openloyalty.io/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.openloyalty.io/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.openloyalty.io/news
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.openloyalty.io/role/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://help.openloyalty.io/whats-new
- group: start
  title: ''
  type: GettingStarted
  url: https://help.openloyalty.io/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.openloyalty.io/
- group: company
  title: ''
  type: Blog
  url: https://www.openloyalty.io/insider
- group: company
  title: ''
  type: BlogRSS
  url: https://www.openloyalty.io/insider/rss.xml
- group: other
  href: https://artifacts.apis.io/open-loyalty/capabilities/open-loyalty-capability-edges.yml
  title: Open Loyalty Business Capability Map
  type: CapabilityMap
  url: capabilities/open-loyalty-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/open-loyalty/agentic-access/open-loyalty-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/open-loyalty-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/open-loyalty/security/open-loyalty-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/open-loyalty-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/open-loyalty/authentication/open-loyalty-authentication.yml
  title: ''
  type: Authentication
  url: authentication/open-loyalty-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OpenLoyalty
- group: company
  title: ''
  type: Website
  url: https://www.openloyalty.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.openloyalty.io/en/latest/api/
- group: commercial
  href: https://artifacts.apis.io/open-loyalty/plans/open-loyalty-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/open-loyalty-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/open-loyalty/rate-limits/open-loyalty-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/open-loyalty-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/open-loyalty/finops/open-loyalty-finops.yml
  title: ''
  type: FinOps
  url: finops/open-loyalty-finops.yml
created: '2026-07-10'
description: Open Loyalty is an API-first, headless loyalty and gamification platform. Every loyalty mechanic - members, transactions, points, tiers/levels, earning rules, reward campaigns, and analytics - is exposed through a documented REST API, so brands assemble custom loyalty experiences on top of Open Loyalty rather than a fixed UI. The platform grew from an open-source loyalty engine (still available as a GitHub Open Source Edition capped at 200 members for testing) into a managed, cloud-hosted SaaS. Requests are JSON over HTTPS, authenticated with a JWT bearer token (per-store and admin login) or a permanent API token. The API is scoped per store using a storeCode path segment, and change events are delivered to consumers via outbound HTTP webhook callbacks.
finops:
- has_sources: true
  method: generated
  name: Open Loyalty Finops
  primary_unit: ''
  service_category: Marketing and Customer Engagement
  slug: open-loyalty-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/open-loyalty.png
json_schemas:
- name: Campaign
  property_count: 6
  slug: open-loyalty-campaign
- name: CustomerRegistration
  property_count: 6
  slug: open-loyalty-customer-registration
- name: Customer
  property_count: 8
  slug: open-loyalty-customer
- name: EarningRule
  property_count: 6
  slug: open-loyalty-earning-rule
- name: Level
  property_count: 5
  slug: open-loyalty-level
- name: PointsTransfer
  property_count: 4
  slug: open-loyalty-points-transfer
- name: Transaction
  property_count: 3
  slug: open-loyalty-transaction
jsonld:
- class_count: 7
  name: Open Loyalty Context
  property_count: 28
  slug: open-loyalty-context
layout: provider
modified: '2026-10-06'
name: Open Loyalty
nav: Providers
network: true
overview: 'Open Loyalty publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Authorization API, Earning Rules API, Members API, and 4 more. Tagged areas include Loyalty, Gamification, Rewards, Points, and Loyalty Program.


  The Open Loyalty catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Open Loyalty''s developer surface includes changelog, support, pricing, getting-started guide, API reference, engineering blog, authentication, and 28 more developer resources.'
plans:
- name: Open Loyalty Plans Pricing
  plan_count: 3
  slug: open-loyalty-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 3
  name: Open Loyalty Rate Limits
  slug: open-loyalty-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Open Loyalty API Rules
  rule_count: 64
  severity_counts:
    error: 59
    hint: 0
    info: 2
    warn: 3
  slug: open-loyalty-rules
score:
  band: developing
  composite: 50.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.09
  coverage:
    artifact_dirs: 32
    catalog_earned: 68.8
    catalog_earned_first_party: 0.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 68.0
    developer_ergonomics: 61.7
    discoverability: 75.0
    operational_transparency: 47.6
  previous_composite: 50.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/open-loyalty/open-loyalty-2026-08-07T190513.png
security:
- kind: authentication
  name: Open Loyalty Authentication
  slug: open-loyalty-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Open Loyalty Domain Security
  slug: open-loyalty-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: open-loyalty-create-and-buy-campaign
  slug: open-loyalty-create-and-buy-campaign
  url: https://artifacts.apis.io/open-loyalty/skills/open-loyalty-create-and-buy-campaign.md
- name: open-loyalty-login
  slug: open-loyalty-login
  url: https://artifacts.apis.io/open-loyalty/skills/open-loyalty-login.md
- name: open-loyalty-register-and-get-member
  slug: open-loyalty-register-and-get-member
  url: https://artifacts.apis.io/open-loyalty/skills/open-loyalty-register-and-get-member.md
slug: open-loyalty
tags:
- Loyalty
- Gamification
- Rewards
- Points
- Loyalty Program
- Customer Engagement
- Headless
- API-First
- Loyalty & Incentives
website: https://www.openloyalty.io
---
