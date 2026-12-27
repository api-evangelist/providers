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
api_count: 2
apis:
- description: Sheetz Distribution Services EDI and API integration capabilities enable suppliers and trading partners to exchange electronic data interchange documents including purchase orders, invoices, advance s
  name: Sheetz EDI Integration
  slug: sheetz-edi-integration
- description: The Sheetz Rewards loyalty platform powered by Ignite Retail Technology provides a unified loyalty engine with advanced data insights and integration across point of sale, mobile, and digital channels
  name: Sheetz Loyalty and Rewards API
  slug: sheetz-loyalty-api
artifact_total: 20
common:
- group: commercial
  href: https://artifacts.apis.io/sheetz/plans/sheetz-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sheetz-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sheetz/rate-limits/sheetz-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sheetz-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sheetz/finops/sheetz-finops.yml
  title: ''
  type: FinOps
  url: finops/sheetz-finops.yml
- group: auth
  href: https://artifacts.apis.io/sheetz/security/sheetz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sheetz-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sheetz
- group: company
  title: ''
  type: Website
  url: https://www.sheetz.com
- group: other
  title: ''
  type: Loyalty Program
  url: https://www.sheetz.com/mySheetz
- group: build
  title: ''
  type: EDI Integration
  url: https://www.b2bgateway.net/trading-partner/sheetz-distribution-services/
- group: company
  title: ''
  type: Careers
  url: https://www.sheetz.com/careers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sheetz.com/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sheetz.com/legal/terms-of-use
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sheetz
- group: agent
  title: ''
  type: LlmsText
  url: https://sheetz.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.sheetz.com/newsroom
created: '2025-01-01'
description: Sheetz, Inc. is an American chain of convenience stores and coffee shops headquartered in Altoona, Pennsylvania. Operating more than 800 company-owned stores across Pennsylvania, West Virginia, Maryland, Ohio, Virginia, North Carolina, and Michigan, Sheetz is one of the largest convenience store chains in the United States. The company offers fuel, food service, coffee, and retail products, supported by a mobile app for ordering, rewards, and store locator services. Sheetz provides B2B EDI and API integration capabilities for suppliers and distribution partners.
features:
- description: Order ahead through the Sheetz mobile app for food, drinks, and fuel.
  name: Mobile Ordering
- description: Earn and redeem points through the MySheetz Card loyalty program powered by Ignite Retail Technology.
  name: Loyalty Rewards
- description: Pay via mobile app at the pump and in-store with integrated digital wallet support.
  name: Digital Payments
- description: Find nearby Sheetz locations, hours, services, and amenities via API or mobile app.
  name: Store Locator
- description: B2B EDI integration for suppliers covering purchase orders, invoices, and advance ship notices.
  name: EDI Integration
- description: Access current fuel prices across Sheetz locations for integration with third-party mapping and fleet services.
  name: Fuel Price API
finops:
- has_sources: false
  method: generated
  name: Sheetz Finops
  primary_unit: request
  service_category: API
  slug: sheetz-finops
  template: true
image: https://upload.wikimedia.org/wikipedia/commons/thumb/8/8f/Sheetz_logo.svg/2560px-Sheetz_logo.svg.png
integrations:
- description: Loyalty platform powering MySheetz Rewards with unified data insights across POS, mobile, and digital.
  name: Ignite Retail Technology
- description: Third-party EDI provider enabling supplier connectivity to Sheetz Distribution Services.
  name: TrueCommerce B2BGateway
- description: POS and payment terminal integration at Sheetz store locations.
  name: Verifone
jsonld:
- class_count: 4
  name: Sheetz Context
  property_count: 20
  slug: sheetz-context
layout: provider
modified: '2026-05-02'
name: Sheetz
nav: Providers
network: true
overview: 'Sheetz is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Convenience Stores, Energy, Food Service, Fortune 500, and Fuel.


  The Sheetz catalog on APIs.io includes 1 JSON-LD context.


  Sheetz''s developer surface includes engineering blog and 13 more developer resources.'
plans:
- name: Sheetz Plans Pricing
  plan_count: 3
  slug: sheetz-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 5
  name: Sheetz Rate Limits
  slug: sheetz-rate-limits
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.03
      facet: regulatory
      mean: 13.2
      score: 13.0
      weight: 0.15
    base: 18.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.12
  coverage:
    artifact_dirs: 11
    catalog_earned: 46.0
    catalog_earned_first_party: 0.0
    catalog_gap: 69.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 12.7
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 18.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sheetz/sheetz-2026-06-20T193759.png
security:
- kind: domain-security
  name: Sheetz Domain Security
  slug: sheetz-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: sheetz
tags:
- Convenience Stores
- Energy
- Food Service
- Fortune 500
- Fuel
- Retail
use_cases:
- description: Connect supplier ERP systems to Sheetz distribution and ordering workflows via EDI.
  name: Supplier Integration
- description: Integrate Sheetz fuel pricing and payment data into fleet management systems.
  name: Fleet Fueling
- description: Connect third-party apps and services to the MySheetz Rewards loyalty engine.
  name: Loyalty Platform Integration
- description: Build integrations for mobile ordering, payment, and pickup at Sheetz locations.
  name: Mobile Commerce
website: https://www.sheetz.com
---
