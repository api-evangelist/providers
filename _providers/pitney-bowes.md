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
    auth_clarity: negotiable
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
  score: 24.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Pitney Bowes Agentic Access
  operation_count: 11
  slug: pitney-bowes-agentic-access
  summary_line: 11 operations · 8 acting
api_count: 1
apis:
- baseURL: https://shipping-api.pitneybowes.com
  baseurl_source: declared
  description: The Address API from Pitney Bowes — 1 operation(s) for address.
  name: Pitney Bowes Address API
  phrasing_intents:
  - id: verifyAddress
    intent: Validate and suggest addresses
    question: Is this address valid, and what's the correct format?
  phrasing_ops: 1
  slug: pitney-bowes-address-api
- baseURL: https://shipping-api.pitneybowes.com
  baseurl_source: declared
  description: The Manifests API from Pitney Bowes — 1 operation(s) for manifests.
  name: Pitney Bowes Manifests API
  phrasing_intents:
  - id: createManifest
    intent: Create a shipping manifest
    question: How do I create a manifest to group packages for a carrier?
  phrasing_ops: 1
  slug: pitney-bowes-manifests-api
- baseURL: https://shipping-api.pitneybowes.com
  baseurl_source: declared
  description: The Pickups API from Pitney Bowes — 2 operation(s) for pickups.
  name: Pitney Bowes Pickups API
  phrasing_intents:
  - id: schedulePickup
    intent: Schedule a shipping pickup
    question: How do I schedule a pickup for my shipping labels?
  - id: cancelPickup
    intent: Cancel a scheduled pickup
    question: How do I cancel a pickup I scheduled?
  phrasing_ops: 2
  slug: pitney-bowes-pickups-api
- baseURL: https://shipping-api.pitneybowes.com
  baseurl_source: declared
  description: The Rating API from Pitney Bowes — 1 operation(s) for rating.
  name: Pitney Bowes Rating API
  phrasing_intents:
  - id: rateParcel
    intent: Get shipping rates for a parcel
    question: What would it cost to ship a package from my warehouse to a customer?
  phrasing_ops: 1
  slug: pitney-bowes-rating-api
- baseURL: https://shipping-api.pitneybowes.com
  baseurl_source: declared
  description: The Reports API from Pitney Bowes — 1 operation(s) for reports.
  name: Pitney Bowes Reports API
  phrasing_intents:
  - id: getTransactionReport
    intent: Get the shipping ledger transaction report
    question: Where can I see the shipping ledger transactions?
  phrasing_ops: 1
  slug: pitney-bowes-reports-api
- baseURL: https://shipping-api.pitneybowes.com
  baseurl_source: declared
  description: The Shipments API from Pitney Bowes — 2 operation(s) for shipments.
  name: Pitney Bowes Shipments API
  phrasing_intents:
  - id: createShipment
    intent: Create a shipment and get a label
    question: How do I create a new shipment and get its shipping label?
  - id: reprintShipment
    intent: Reprint a shipment label
    question: Can I reprint a shipping label I already created?
  - id: voidShipment
    intent: Void a shipment
    question: Can I void a shipment I no longer need?
  phrasing_ops: 3
  slug: pitney-bowes-shipments-api
- baseURL: https://shipping-api.pitneybowes.com
  baseurl_source: declared
  description: The Tracking API from Pitney Bowes — 1 operation(s) for tracking.
  name: Pitney Bowes Tracking API
  phrasing_intents:
  - id: trackParcel
    intent: Track a parcel by tracking number
    question: How do I track a package by its tracking number?
  phrasing_ops: 1
  slug: pitney-bowes-tracking-api
- baseURL: https://shipping-api.pitneybowes.com
  baseurl_source: declared
  description: The Oauth API from Pitney Bowes — 1 operation(s) for oauth.
  name: Pitney Bowes OAUTH API
  phrasing_intents:
  - id: getOAuthToken
    intent: Get an OAuth access token
    question: How do I get an access token for the Pitney Bowes Shipping API?
  phrasing_ops: 1
  slug: pitney-bowes-oauth-api
artifact_total: 25
collections:
- collection_type: open
  name: Pitney Bowes Shipping Address API
  slug: open-pitney-bowes-address-api
- collection_type: open
  name: Pitney Bowes Shipping Address Manifests API
  slug: open-pitney-bowes-manifests-api
- collection_type: open
  name: Pitney Bowes Shipping Address Oauth API
  slug: open-pitney-bowes-oauth-api
- collection_type: open
  name: Pitney Bowes Shipping Address Pickups API
  slug: open-pitney-bowes-pickups-api
- collection_type: open
  name: Pitney Bowes Shipping Address Rating API
  slug: open-pitney-bowes-rating-api
- collection_type: open
  name: Pitney Bowes Shipping Address Reports API
  slug: open-pitney-bowes-reports-api
- collection_type: open
  name: Pitney Bowes Shipping Address Shipments API
  slug: open-pitney-bowes-shipments-api
- collection_type: open
  name: Pitney Bowes Shipping Address Tracking API
  slug: open-pitney-bowes-tracking-api
- collection_type: open
  name: Pitney Bowes Shipping API
  slug: open-pitney-bowes
common:
- group: commercial
  href: https://artifacts.apis.io/pitney-bowes/plans/pitney-bowes-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pitney-bowes-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pitney-bowes/rate-limits/pitney-bowes-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pitney-bowes-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pitney-bowes/finops/pitney-bowes-finops.yml
  title: ''
  type: FinOps
  url: finops/pitney-bowes-finops.yml
- group: company
  title: ''
  type: Website
  url: https://pitneybowes.com
- group: other
  href: https://artifacts.apis.io/pitney-bowes/capabilities/pitney-bowes-capability-edges.yml
  title: Pitney Bowes Business Capability Map
  type: CapabilityMap
  url: capabilities/pitney-bowes-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/pitney-bowes/agentic-access/pitney-bowes-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pitney-bowes-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/pitney-bowes/security/pitney-bowes-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pitney-bowes-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/pitney-bowes/authentication/pitney-bowes-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pitney-bowes-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pitney-bowes/scopes/pitney-bowes-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/pitney-bowes-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PitneyBowes
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pitney-bowes
- group: company
  title: ''
  type: Blog
  url: https://www.pitneybowes.com/us/blog.html
created: '2025-03-01'
description: Pitney Bowes is a global technology company that specializes in providing innovative shipping and mailing solutions. They offer a range of products and services, including postage meters, shipping software, and mail sorting equipment, to help businesses streamline their shipping and mailing processes. With a focus on efficiency and productivity, Pitney Bowes aims to help companies save time and money on their shipping and mailing operations.
finops:
- has_sources: true
  method: generated
  name: Pitney Bowes Finops
  primary_unit: ''
  service_category: Shipping and Mailing
  slug: pitney-bowes-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pitney-bowes.png
layout: provider
modified: '2026-09-16'
name: Pitney Bowes
nav: Providers
network: true
overview: 'Pitney Bowes publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Address API, Manifests API, Pickups API, and 5 more. Tagged areas include Mailing, Shipping, and Fortune 1000.


  The Pitney Bowes catalog on APIs.io includes 1 Spectral governance ruleset.


  Pitney Bowes'' developer surface includes authentication, engineering blog, and 10 more developer resources.'
plans:
- name: Pitney Bowes Plans Pricing
  plan_count: 1
  slug: pitney-bowes-plans-pricing
press:
- date: ''
  title: In the News
  url: https://www.pitneybowes.com/us/newsroom/in-the-news.html
- date: ''
  title: Pitney Bowes Partners with Kyndryl to Harness Cloud and ...
  url: https://www.kyndryl.com/us/en/about-us/news/2021/11/2021-11-04-Pitney-Bowes-Partners-with-Kyndryl-to-Harness-Cloud-and-AI-for-Business-Transformation
- date: ''
  title: Pitney Bowes Delivering New Value through Partnership ...
  url: https://www.investorrelations.pitneybowes.com/news-releases/news-release-details/pitney-bowes-delivering-new-value-through-partnership-ecosystem
- date: ''
  title: Pitney Bowes Forms a New Data Practice to Drive Digital ...
  url: https://www.investorrelations.pitneybowes.com/news-releases/news-release-details/pitney-bowes-forms-new-data-practice-drive-digital
- date: ''
  title: Pitney Bowes to Deploy Ambi Robotics AI-Powered ...
  url: https://www.ambirobotics.com/media/pitney-bowes-deploys-ambisort/
random_paper: 14
rate_limits:
- limit_count: 1
  name: Pitney Bowes Rate Limits
  slug: pitney-bowes-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Pitney Bowes API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: pitney-bowes-rules
scopes:
- name: Pitney Bowes Scopes
  scope_count: 0
  slug: pitney-bowes-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: emerging
  composite: 25.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 25.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.25
  coverage:
    artifact_dirs: 21
    catalog_earned: 40.5
    catalog_earned_first_party: 0.0
    catalog_gap: 74.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 46.3
    developer_ergonomics: 23.3
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 25.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/pitney-bowes/pitney-bowes-2026-06-20T191739.png
security:
- kind: authentication
  name: Pitney Bowes Authentication
  slug: pitney-bowes-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Pitney Bowes Domain Security
  slug: pitney-bowes-domain-security
  summary_line: TLSv1.2 · HSTS · DNSSEC · DMARC
slug: pitney-bowes
tags:
- Mailing
- Shipping
- Fortune 1000
website: https://pitneybowes.com
---
