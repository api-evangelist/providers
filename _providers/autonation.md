---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: AutoNation operates a digital retail platform at autonation.com that enables consumers to browse new and used vehicle inventory, configure purchases, apply for financing, and schedule vehicle deliveri
  name: AutoNation Digital Retail Platform
  slug: digital-retail
- description: AutoNation provides online and app-based service appointment scheduling for vehicle maintenance and repairs at AutoNation dealership service centers across the United States. Customers can schedule oi
  name: AutoNation Service Scheduling
  slug: service-scheduling
artifact_total: 18
common:
- group: commercial
  href: https://artifacts.apis.io/autonation/finops/autonation-finops.yml
  title: ''
  type: FinOps
  url: finops/autonation-finops.yml
- group: agent
  href: https://artifacts.apis.io/autonation/llms/autonation-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/autonation-llms.txt
- group: commercial
  href: https://artifacts.apis.io/autonation/plans/autonation-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/autonation-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/autonation/rate-limits/autonation-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/autonation-rate-limits.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://autonation.developer.azure-api.net/
- group: start
  title: ''
  type: Login
  url: https://autonation.developer.azure-api.net/signin
- group: operate
  title: ''
  type: Support
  url: https://www.autonation.com/frequently-asked-questions
- group: auth
  href: https://artifacts.apis.io/autonation/security/autonation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/autonation-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/autonation
- group: company
  title: ''
  type: Website
  url: https://www.autonation.com
coverage:
  checked: '2026-09-18'
  detail: AutoNation runs an Azure API Management gateway at api.autonation.com and a developer portal at autonation.developer.azure-api.net, but the portal is sign-in gated and its anonymous API and product listings both return an empty value[] — no API, contract, or reference is published to the public; the only agent-facing document is a consumer-oriented llms.txt on www.autonation.com, and every other www path answers a Cloudflare bot challenge (403, x-bot-score 1) to our crawler.
  evidence:
  - status: 200
    url: https://autonation.developer.azure-api.net/developer/apis?api-version=2022-04-01-preview
  - status: 200
    url: https://autonation.developer.azure-api.net/developer/products?api-version=2022-04-01-preview
  - status: 200
    url: https://autonation.developer.azure-api.net/signin
  - status: 404
    url: https://api.autonation.com/openapi.json
  - status: 200
    url: https://www.autonation.com/llms.txt
  - status: 403
    url: https://www.autonation.com/openapi.json
  - status: 403
    url: https://www.autonation.com/frequently-asked-questions
  - status: 200
    url: https://www.linkedin.com/company/autonation
  reason: partner-login
  state: gated
created: '2026-03-21'
description: AutoNation is the largest automotive retailer in the United States, operating over 250 new and used vehicle franchises along with collision centers, parts and service operations, and AutoNation USA used-vehicle stores. The company sells vehicles across most major OEM brands and provides digital retail, financing, and service scheduling capabilities through its website and mobile applications.
features:
- description: Online vehicle search and purchase workflow allowing customers to browse inventory, configure deals, and complete purchases digitally without visiting a dealership.
  name: Digital Vehicle Shopping
- description: Integrated financing platform allowing customers to apply for vehicle loans and lease programs online through AutoNation's lending partners.
  name: AutoNation Finance
- description: Online and mobile service appointment booking for AutoNation dealership service centers nationwide.
  name: Service Scheduling
- description: Used vehicle retail stores offering one-price, no-haggle buying experience for pre-owned vehicles with digital purchase capabilities.
  name: AutoNation USA
- description: Network of AutoNation collision centers providing auto body repair and insurance claim coordination services.
  name: Collision Center Network
finops:
- has_sources: true
  method: generated
  name: AutoNation Finops
  primary_unit: ''
  service_category: Automotive Retail
  slug: autonation-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/autonation.png
integrations:
- description: Integration with manufacturer dealer portals and ordering systems from Ford, GM, Toyota, BMW, Mercedes-Benz, and other OEM brands.
  name: OEM Dealer Systems
- description: Connection to DMS platforms (Reynolds and Reynolds, CDK Global) for inventory, service, and customer data management across dealerships.
  name: Dealer Management Systems
- description: Integration with captive and third-party lenders for vehicle financing application routing and deal structuring.
  name: AutoNation Finance Partners
layout: provider
modified: '2026-09-18'
name: AutoNation
nav: Providers
network: true
overview: 'AutoNation is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Automotive Retail, Car Dealership, Vehicle Sales, Auto Finance, and Service Scheduling.


  AutoNation''s developer surface includes support and 9 more developer resources.'
plans:
- name: AutoNation Plans Pricing
  plan_count: 1
  slug: autonation-plans-pricing
press:
- date: ''
  title: 'AutoNation Auto Auctions: Dealer Auto Auctions'
  url: https://www.autonationautoauction.com/
- date: ''
  title: 'AutoNation: New Cars, Used Cars For Sale, Car Dealers and ...'
  url: https://www.autonation.com/
- date: ''
  title: FORD Of Margate Florida Inventory (Autonation)
  url: https://www.youtube.com/watch?v=8U8p3nSqh84
- date: ''
  title: AutoNation USA | Used Car Dealership with Used Cars for ...
  url: https://www.autonationusa.com/
- date: ''
  title: 'AutoNation on Instagram: "The Stanley Cup stopped by ...'
  url: https://www.instagram.com/reel/DPfLQt8jdpz/
random_paper: 10
rate_limits:
- limit_count: 1
  name: AutoNation Rate Limits
  slug: autonation-rate-limits
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 17.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.31
  coverage:
    artifact_dirs: 12
    catalog_earned: 48.0
    catalog_earned_first_party: 16.0
    catalog_gap: 67.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 64.3
    operational_transparency: 19.0
  previous_composite: 15.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/autonation/autonation-2026-06-20T172705.png
security:
- kind: domain-security
  name: AutoNation Domain Security
  slug: autonation-domain-security
  summary_line: TLSv1.3 · DMARC
slug: autonation
tags:
- Automotive Retail
- Car Dealership
- Vehicle Sales
- Auto Finance
- Service Scheduling
- Used Vehicles
- Fortune 500
use_cases:
- description: Browse new vehicle inventory from major OEM brands at AutoNation dealerships and complete purchases through the digital retail platform.
  name: New Vehicle Purchase
- description: Search and purchase certified pre-owned and used vehicles through AutoNation's dealership network and AutoNation USA standalone stores.
  name: Used Vehicle Acquisition
- description: Schedule and manage routine and warranty vehicle service appointments at AutoNation dealership service departments.
  name: Vehicle Service Management
- description: Apply for vehicle financing online and receive pre-approval decisions integrated into the vehicle purchase workflow.
  name: Auto Finance Application
website: https://www.autonation.com
---
