---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    markdown_negotiation: na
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
  score: 0.6
  scored_at: '2026-12-26'
api_count: 5
apis:
- baseURL: https://ACCOUNT.memberful.com/api/graphql
  baseurl_source: declared
  description: Query members and their profiles, emails, subscriptions, downloads, and custom JSON metadata (up to 50 keys), and create, update, or delete members through GraphQL mutations. Cursor-based pagination (
  name: Memberful Members API
  slug: memberful-members-api
- baseURL: https://ACCOUNT.memberful.com/api/graphql
  baseurl_source: declared
  description: Read and manage member subscriptions - the link between a member and the pass/plan they pay for - including status, current period, trial state, activation and expiration, and the associated plan pric
  name: Memberful Subscriptions API
  slug: memberful-subscriptions-api
- baseURL: https://ACCOUNT.memberful.com/api/graphql
  baseurl_source: declared
  description: Query the passes members subscribe to (called "Plans" in the dashboard) and the plans (pricing options such as monthly or annual) within each pass, including price, interval, and label. Coupons that d
  name: Memberful Plans and Passes API
  slug: memberful-plans-api
- baseURL: https://ACCOUNT.memberful.com/api/graphql
  baseurl_source: declared
  description: Query orders (transaction records) for a member or account, including totals, status, coupons applied, and the member and plan involved. Orders back the order.purchased, order.completed, order.refunde
  name: Memberful Orders API
  slug: memberful-orders-api
- description: OAuth 2.0 Authorization Code flow (with PKCE) for signing members into external apps. Authorize at /oauth, exchange the code at /oauth/token, then query the signed-in member at /api/graphql/member. Ac
  name: Memberful OAuth SSO API
  slug: memberful-oauth-sso-api
artifact_total: 12
collections:
- collection_type: open
  name: Memberful GraphQL API
  slug: open-memberful
common:
- group: company
  title: ''
  type: Blog
  url: https://memberful.com/blog
- group: auth
  href: https://artifacts.apis.io/memberful/security/memberful-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/memberful-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/memberful/security/memberful-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/memberful-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/memberful
- group: company
  title: ''
  type: Website
  url: https://memberful.com
- group: docs
  title: ''
  type: Documentation
  url: https://memberful.com/help/custom-development-and-api/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/memberful
- group: commercial
  href: https://artifacts.apis.io/memberful/plans/memberful-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/memberful-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/memberful/rate-limits/memberful-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/memberful-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/memberful/finops/memberful-finops.yml
  title: ''
  type: FinOps
  url: finops/memberful-finops.yml
created: '2026-07-05'
description: Memberful is a membership and subscription platform (owned by Patreon) that lets independent publishers, educators, and creators sell memberships, subscriptions, digital downloads, podcasts, and courses on their own site while Memberful handles checkout, recurring billing (via Stripe), and member management. Its public developer surface is a GraphQL API served per account at https://ACCOUNT.memberful.com/api/graphql, authenticated with an API key (bearer token) or OAuth 2.0 access token, covering Members, Subscriptions, Plans/Passes, Coupons, and Orders through queries and mutations. Memberful also provides OAuth 2.0 single sign-on for apps and HMAC-signed webhooks for member, subscription, plan, order, and download events.
finops:
- has_sources: true
  method: generated
  name: Memberful Finops
  primary_unit: ''
  service_category: Membership and Subscription Commerce
  slug: memberful-finops
  template: false
graphqls:
- description: Memberful (a Patreon-owned membership and subscription platform) exposes a **native GraphQL API** - this is a real, documented GraphQL surface, not a REST-to-GraphQL projection.
  name: Memberful GraphQL API
  slug: memberful-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/memberful.png
layout: provider
modified: '2026-10-06'
name: Memberful
nav: Providers
network: true
overview: 'Memberful is listed with 5 APIs on the [APIs.io](https://apis.io/) network, including Members API, Subscriptions API, Plans and Passes API, and 2 more. Tagged areas include Membership, Subscription, Payments, Creators, and GraphQL.


  Memberful''s developer surface includes engineering blog, documentation, and 8 more developer resources.'
plans:
- name: Memberful Plans Pricing
  plan_count: 3
  slug: memberful-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 4
  name: Memberful Rate Limits
  slug: memberful-rate-limits
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 19.5
      score: 11.4
      weight: 0.15
    base: 13.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.69
  coverage:
    artifact_dirs: 11
    catalog_earned: 46.0
    catalog_earned_first_party: 0.0
    catalog_gap: 69.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 13.5
    discoverability: 71.4
    operational_transparency: 21.4
  previous_composite: 12.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 11.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/memberful/memberful-2026-08-07T172455.png
security:
- kind: domain-security
  name: Memberful Domain Security
  slug: memberful-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Memberful Vulnerability Disclosure
  slug: memberful-vulnerability-disclosure
  summary_line: no policy recorded
slug: memberful
tags:
- Membership
- Subscription
- Payments
- Creators
- GraphQL
- Patreon
website: https://memberful.com
---
