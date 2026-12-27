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
  band: human-only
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.3
  scored_at: '2026-12-26'
api_count: 12
apis:
- description: 'Create, enroll, retrieve, update, delete, search, and merge loyalty members, and read a member''s activity and activity summary. Documented operations include POST /users, GET/PATCH /users/{memberId}, '
  name: Annex Cloud Members API
  slug: annex-cloud-members-api
- description: 'Record purchase and non-purchase transactions that issue loyalty points, and manage their lifecycle. Documented operations include POST /issuance (create, including non-purchase), PUT/PATCH /issuance '
  name: Annex Cloud Issuance and Transactions API
  slug: annex-cloud-issuance-transactions-api
- description: Give, redeem, and award loyalty points to members, including across multiple point buckets (Multi-Point Bucket V3). The documented operation is POST /points to add, redeem, or award points for a membe
  name: Annex Cloud Multi-Point Bucket Points API
  slug: annex-cloud-points-api
- description: Track and read the loyalty actions and activities performed against a site. The documented operation is GET /actions/{status} (with status set to "all" to retrieve every activity), complementing per-m
  name: Annex Cloud Activity and Actions API
  slug: annex-cloud-activity-actions-api
- description: Manage the products participating in a loyalty program and their point calculation. Documented operations include POST /products, POST /bulkproducts, GET /products/{prod_id}, PATCH /products/{prod_id}
  name: Annex Cloud Products API
  slug: annex-cloud-products-api
- description: Submit cart and order data and upload purchase receipts to drive loyalty accrual. Documented operations include POST /cart and receipt intake such as upload-by-URL. Endpoint paths are documented on th
  name: Annex Cloud Orders and Receipts API
  slug: annex-cloud-orders-receipts-api
- description: Power Refer A Friend (referral) programs - generate and track referral invitations across email, SMS, social, and unique links, and reward advocates and referred friends. Exposed as the Refer A Friend
  name: Annex Cloud Refer A Friend API
  slug: annex-cloud-refer-a-friend-api
- description: 'Manage internal users and issue the JWT tokens used to authenticate calls to the rest of the Loyalty Experience Platform. The documentation states you can create, update, and fetch an internal user''s '
  name: Annex Cloud Tenant and Authentication API
  slug: annex-cloud-tenant-auth-api
- description: Registration as a Service - hosted member registration and account creation flows that plug into the loyalty program. Listed as a distinct module on the Annex Cloud developer portal; detailed endpoint
  name: Annex Cloud Registration as a Service API
  slug: annex-cloud-registration-as-a-service-api
- description: Incentive Engine Management - configure the rules, promotions, and reward logic that govern how members earn and redeem across the loyalty program. Listed as a distinct module on the developer portal;
  name: Annex Cloud Incentive Engine Management API
  slug: annex-cloud-incentive-engine-api
- description: Privacy Policy Management - manage member consent and privacy-related requests such as transaction erasure (right-to-be-forgotten), complementing the transactionErasure operations documented on the Me
  name: Annex Cloud Privacy Policy Management API
  slug: annex-cloud-privacy-policy-management-api
- description: Webhooks and Webhook Events - subscribe to loyalty events so external systems receive HTTP POST callbacks when members, points, transactions, or referrals change. Server-to-endpoint HTTP callbacks, no
  name: Annex Cloud Webhooks API
  slug: annex-cloud-webhooks-api
artifact_total: 16
common:
- group: auth
  href: https://artifacts.apis.io/annex-cloud/security/annex-cloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/annex-cloud-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/annex-cloud
- group: company
  title: ''
  type: Website
  url: https://www.annexcloud.com
- group: docs
  title: ''
  type: Documentation
  url: https://annexcloud.redocly.app/introduction-1
- group: start
  title: ''
  type: SignUp
  url: https://www.annexcloud.com/api-documentation/
- group: commercial
  href: https://artifacts.apis.io/annex-cloud/plans/annex-cloud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/annex-cloud-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/annex-cloud/rate-limits/annex-cloud-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/annex-cloud-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/annex-cloud/finops/annex-cloud-finops.yml
  title: ''
  type: FinOps
  url: finops/annex-cloud-finops.yml
created: '2026-07-10'
description: Annex Cloud is an enterprise loyalty and customer retention platform. Its Loyalty Experience Platform is built on a set of RESTful APIs that let brands enroll and manage loyalty members, issue and redeem points, track member activity and transactions, run referral (Refer A Friend) programs, and wire loyalty into commerce and marketing stacks. The APIs are documented publicly on a Redocly developer portal, but access is gated - credentials are provisioned per customer and the base host is tenant-specific. Authentication is JWT-based, created through the Tenant API, and prospective users are directed to "Contact your Customer Success Manager for assistance with API Connectors." No public self-serve signup, sandbox, or published pricing is offered; this is an enterprise, partner/customer-gated API.
finops:
- has_sources: true
  method: generated
  name: Annex Cloud Finops
  primary_unit: ''
  service_category: Loyalty and Customer Retention
  slug: annex-cloud-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/annex-cloud.png
layout: provider
modified: '2026-07-10'
name: Annex Cloud
nav: Providers
network: true
overview: 'Annex Cloud is listed with 12 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Loyalty, Customer Retention, Rewards, Points, and Referrals.


  Annex Cloud''s developer surface includes documentation, signup flow, and 6 more developer resources.'
plans:
- name: Annex Cloud Plans Pricing
  plan_count: 1
  slug: annex-cloud-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 2
  name: Annex Cloud Rate Limits
  slug: annex-cloud-rate-limits
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 13.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.01
  coverage:
    artifact_dirs: 7
    catalog_earned: 39.0
    catalog_earned_first_party: 0.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 62.5
    operational_transparency: 4.8
  previous_composite: 11.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/annex-cloud/annex-cloud-2026-07-25T200301.png
security:
- kind: domain-security
  name: Annex Cloud Domain Security
  slug: annex-cloud-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: annex-cloud
tags:
- Loyalty
- Customer Retention
- Rewards
- Points
- Referrals
- Customer Engagement
- Enterprise
- Gated Access
- Loyalty & Incentives
website: https://www.annexcloud.com
---
