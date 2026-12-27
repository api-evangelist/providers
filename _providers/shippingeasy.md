---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    error_semantics: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: ShippingEasy Agentic Access
  operation_count: 8
  slug: shippingeasy-agentic-access
  summary_line: 8 operations · 3 acting
api_count: 1
apis:
- baseURL: https://app.shippingeasy.com/api
  baseurl_source: declared
  description: Order create, look up, status update, and cancellation.
  name: ShippingEasy Orders API
  slug: shippingeasy-orders-api
- baseURL: https://app.shippingeasy.com/api
  baseurl_source: declared
  description: API-enabled stores configured in the ShippingEasy account.
  name: ShippingEasy Stores API
  slug: shippingeasy-stores-api
artifact_total: 9
collections:
- collection_type: open
  name: ShippingEasy Customer API
  slug: open-shippingeasy-customer-api
- collection_type: open
  name: ShippingEasy Customer Orders API
  slug: open-shippingeasy-orders-api
- collection_type: open
  name: ShippingEasy Customer Orders Stores API
  slug: open-shippingeasy-stores-api
common:
- group: agent
  href: https://artifacts.apis.io/shippingeasy/agentic-access/shippingeasy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/shippingeasy-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/shippingeasy/security/shippingeasy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shippingeasy-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/shippingeasy/authentication/shippingeasy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shippingeasy-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://shippingeasy.com
- group: commercial
  title: ''
  type: Pricing
  url: https://shippingeasy.com/pricing/
- group: other
  title: ''
  type: Features
  url: https://shippingeasy.com/features/
- group: build
  title: ''
  type: Integrations
  url: https://shippingeasy.com/integrationpartners/
- group: other
  title: ''
  type: ShippingAPI
  url: https://shippingeasy.com/shipping-api/
- group: docs
  title: ''
  type: Documentation
  url: https://shippingeasy.readme.io/reference/getting-started
- group: start
  title: ''
  type: Signup
  url: https://app.shippingeasy.com/customer/new
- group: start
  title: ''
  type: Login
  url: https://app.shippingeasy.com/login
- group: other
  title: ''
  type: APICredentials
  url: https://app.shippingeasy.com/settings/api_credentials
- group: operate
  title: ''
  type: Support
  url: https://support.shippingeasy.com
- group: company
  title: ''
  type: Blog
  url: https://shippingeasy.com/blog/
- group: company
  title: ''
  type: Careers
  url: https://shippingeasy.com/careers/
- group: other
  title: ''
  type: Parent
  url: https://auctane.com
- group: other
  title: ''
  type: SisterBrand
  url: https://www.shipengine.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ShippingEasy
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/ShippingEasy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/shippingeasy
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/ShippingEasy
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/ShippingEasy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shippingeasy.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shippingeasy.com/privacy-policy/
- group: other
  href: https://artifacts.apis.io/shippingeasy/privacy/shippingeasy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/shippingeasy-privacy-policy.yml
created: '2026-05-25'
description: ShippingEasy is an Austin, Texas shipping software platform for online merchants, providing multi-carrier label printing with discounted USPS, UPS, FedEx, and DHL rates, automated order import and workflow rules, inventory and product management, branded tracking, customer email marketing, and reporting. ShippingEasy was acquired by Stamps.com in 2016 and is part of the Auctane portfolio of shipping brands, which also includes ShipStation, ShipEngine, ShipWorks, MetaPack, Packlink, and Endicia. The company exposes a public Customer API focused on sending orders into ShippingEasy from custom marketplaces or storefronts not already covered by the built-in integration catalog; for fuller multi-carrier label, rate, and tracking APIs, ShippingEasy directs developers to sister brand ShipEngine.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/shippingeasy.png
layout: provider
modified: '2026-05-25'
name: ShippingEasy
nav: Providers
network: true
overview: 'ShippingEasy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Orders API and Stores API. Tagged areas include Shipping, Logistics, Multi-Carrier, Labels, and Order Management.


  The ShippingEasy catalog on APIs.io includes 1 Spectral governance ruleset.


  ShippingEasy''s developer surface includes authentication, pricing, documentation, signup flow, support, engineering blog, YouTube channel, and 18 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: ShippingEasy API Rules
  rule_count: 65
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 1
  slug: shippingeasy-rules
score:
  band: thin
  composite: 33.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.89
  coverage:
    artifact_dirs: 14
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 13.6
    contract_quality: 57.0
    developer_ergonomics: 39.5
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 33.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/shippingeasy/shippingeasy-2026-06-20T193821.png
security:
- kind: authentication
  name: ShippingEasy Authentication
  slug: shippingeasy-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: ShippingEasy Domain Security
  slug: shippingeasy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: shippingeasy
tags:
- Shipping
- Logistics
- Multi-Carrier
- Labels
- Order Management
- E-Commerce
- Auctane
- Stamps.com
website: https://shippingeasy.com
---
