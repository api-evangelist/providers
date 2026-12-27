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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Last-mile express parcel API covering pincode serviceability, bulk and single waybill generation, order creation/manifestation, shipment tracking, order edit and cancel, shipping-charge invoicing, pac
  name: Delhivery Express Last-Mile API
  slug: delhivery-express-last-mile-api
- description: 'Self-service B2C shipping APIs exposed through the Delhivery One developer portal: pincode serviceability, fetch waybill, client warehouse creation/updation, package shipment creation/updation, shipme'
  name: Delhivery One B2C Shipping API
  slug: delhivery-one-b2c-shipping-api
- description: OS1 is Delhivery's operating-system platform for logistics; its API reference documents REST endpoints across the OS1 sandbox and production environments for building on the underlying logistics infra
  name: Delhivery OS1 Platform API
  slug: delhivery-os1-platform-api
artifact_total: 6
asyncapis:
- description: ''
  name: Delhivery Tracking Webhooks
  slug: delhivery-tracking-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://www.delhivery.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://one.delhivery.com/developer-portal/documents
- group: docs
  title: ''
  type: Documentation
  url: https://delhivery-express-api-doc.readme.io/
- group: docs
  title: ''
  type: APIReference
  url: https://delhivery-express-api-doc.readme.io/reference/introduction-1
- group: start
  title: ''
  type: GettingStarted
  url: https://delhivery-express-api-doc.readme.io/reference/getting-started-with-your-api
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.delhivery.com/docs/client-developer-portal-1
- group: operate
  title: ''
  type: Support
  url: https://delhivery-express-api-doc.readme.io/reference/escalation-matrix
- group: company
  title: ''
  type: Blog
  url: https://www.delhivery.com/blog-2/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.delhivery.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://one.delhivery.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.delhivery.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.delhivery.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/delhivery
- group: design
  href: https://artifacts.apis.io/delhivery/asyncapi/delhivery-tracking-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/delhivery-tracking-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/delhivery/authentication/delhivery-authentication.yml
  title: ''
  type: Authentication
  url: authentication/delhivery-authentication.yml
- group: design
  href: https://artifacts.apis.io/delhivery/conventions/delhivery-conventions.yml
  title: ''
  type: Conventions
  url: conventions/delhivery-conventions.yml
- group: design
  href: https://artifacts.apis.io/delhivery/components/delhivery-components.yml
  title: ''
  type: Components
  url: components/delhivery-components.yml
- group: agent
  href: https://artifacts.apis.io/delhivery/llms/delhivery-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/delhivery-llms.txt
- group: auth
  href: https://artifacts.apis.io/delhivery/security/delhivery-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/delhivery-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/delhivery/terms/delhivery-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/delhivery-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/delhivery/privacy/delhivery-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/delhivery-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/delhivery/eligibility/delhivery-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/delhivery-eligibility.yml
created: '2026-07-17'
description: Delhivery is India's largest integrated third-party logistics (3PL) service provider, offering express parcel delivery, part-truckload and full-truckload freight, warehousing, supply-chain services, cross-border logistics and shipment tracking. Its developer platform exposes REST APIs for pincode serviceability, waybill generation, order creation and manifestation, shipment tracking (pull and webhook push), shipping-cost invoicing, packing-slip and shipping-label generation, pickup requests, client-warehouse management and NDR (non-delivery report) actions. APIs are consumed with a client API token and are documented across the Delhivery One developer portal, the Express Last-Mile API reference (ReadMe) and the OS1 platform docs.
image: https://www.delhivery.com/banner/homepage.webp
layout: provider
modified: '2026-07-18'
name: Delhivery
nav: Providers
network: true
overview: 'Delhivery is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Logistics, Shipping, Supply Chain, and Freight.


  The Delhivery catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Delhivery''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 15 more developer resources.'
random_paper: 12
score:
  band: thin
  composite: 32.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    base: 33.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.12
  coverage:
    artifact_dirs: 15
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 60.5
    discoverability: 78.6
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 32.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/delhivery/delhivery-2026-07-25T211645.png
security:
- kind: authentication
  name: Delhivery Authentication
  slug: delhivery-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Delhivery Domain Security
  slug: delhivery-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: delhivery
tags:
- Company
- Logistics
- Shipping
- Supply Chain
- Freight
- E-Commerce
- Tracking
- Fulfillment
- India
website: https://www.delhivery.com
---
