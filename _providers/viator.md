---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.7
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 48
  human_in_the_loop: 0
  name: Viator Agentic Access
  operation_count: 86
  slug: viator-agentic-access
  summary_line: 86 operations · 48 acting
api_count: 4
apis:
- baseURL: https://viatorapi.viator.com/service
  baseurl_source: contract
  description: Attraction services
  name: Viator Attraction services API
  slug: viator-attraction-services-api
- baseURL: https://api.viator.com/partner
  baseurl_source: declared
  description: The Attractions API from Viator — 2 operation(s) for attractions.
  name: Viator Attractions API
  slug: viator-attractions-api
- baseURL: https://api.viator.com/partner
  baseurl_source: declared
  description: The Auxiliary API from Viator — 6 operation(s) for auxiliary.
  name: Viator Auxiliary API
  slug: viator-auxiliary-api
- baseURL: https://api.viator.com/partner
  baseurl_source: declared
  description: The Availability API from Viator — 4 operation(s) for availability.
  name: Viator Availability API
  slug: viator-availability-api
- baseURL: https://viatorapi.viator.com/service
  baseurl_source: contract
  description: Booking services
  name: Viator Booking services API
  slug: viator-booking-services-api
- baseURL: https://api.viator.com/partner
  baseurl_source: declared
  description: The Bookings API from Viator — 13 operation(s) for bookings.
  name: Viator Bookings API
  slug: viator-bookings-api
- baseURL: https://api.viator.com/partner
  baseurl_source: declared
  description: This section lists endpoints that are no longer recommended for new or updated integrations. These endpoints remain available for existing connections only, will stop receiving new features or behavio
  name: Viator Deprecated API
  slug: viator-deprecated-api
- baseURL: https://viatorapi.viator.com/service
  baseurl_source: contract
  description: Deprecated services
  name: Viator Deprecated services API
  slug: viator-deprecated-services-api
- baseURL: https://viatorapi.viator.com/service
  baseurl_source: contract
  description: General services
  name: Viator General services API
  slug: viator-general-services-api
- baseURL: https://api.viator.com/partner
  baseurl_source: declared
  description: The Payments API from Viator — 1 operation(s) for payments.
  name: Viator Payments API
  slug: viator-payments-api
- baseURL: https://viatorapi.viator.com/service
  baseurl_source: contract
  description: Product services
  name: Viator Product services API
  slug: viator-product-services-api
- baseURL: https://api.viator.com/partner
  baseurl_source: declared
  description: The Products API from Viator — 7 operation(s) for products.
  name: Viator Products API
  slug: viator-products-api
- baseURL: https://api.viator.com/partner
  baseurl_source: declared
  description: 'This section describes all the possible services, some of which are mandatory, that reservation systems can develop to integrate with Viator. All API requests made by Viator to the reservation system '
  name: Viator Reservation system APIs API
  slug: viator-reservation-system-apis-api
- baseURL: https://viatorapi.viator.com/service
  baseurl_source: contract
  description: Support services
  name: Viator Support services API
  slug: viator-support-services-api
- baseURL: https://viatorapi.viator.com/service
  baseurl_source: contract
  description: Taxonomy services
  name: Viator Taxonomy services API
  slug: viator-taxonomy-services-api
- baseURL: https://viatorapi.viator.com/service
  baseurl_source: contract
  description: Utility services
  name: Viator Utility services API
  slug: viator-utility-services-api
- baseURL: https://api.viator.com/partner
  baseurl_source: declared
  description: 'This section describes the Viator built API(s) available for reservation system consumption. **Note**: For these APIs, the request is sent **to** Viator and the response is received **from** Viator.'
  name: Viator APIs
  slug: viator-viator-apis-api
artifact_total: 32
asyncapis:
- description: ''
  name: Viator Events
  slug: viator-events
collections:
- collection_type: open
  name: Viator API Documentation & Specification - Affiliate Partners
  slug: open-viator-affiliate-api-v1
- collection_type: open
  name: Viator API Documentation & Specification – Merchant Partners
  slug: open-viator-merchant-api-v1
- collection_type: open
  name: Viator Partner API
  slug: open-viator-partner-api-v2
- collection_type: open
  name: Viator Reservation System API
  slug: open-viator-reservation-system-api
common:
- group: other
  href: https://artifacts.apis.io/viator/capabilities/viator-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/viator-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/viator/agentic-access/viator-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/viator-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/viator/security/viator-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/viator-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/viator/authentication/viator-authentication.yml
  title: ''
  type: Authentication
  url: authentication/viator-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.viator.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.viator.com/partner-api/technical/
- group: start
  title: ''
  type: Portal
  url: https://partnerresources.viator.com/
- group: operate
  title: ''
  type: Support
  url: https://partnerhelp.viator.com/en
- group: company
  title: ''
  type: Blog
  url: https://partnerresources.viator.com/blog/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/viator
- group: build
  href: https://artifacts.apis.io/viator/collections/Viator-Basic-Access-Affiliate-API-v2.postman_collection.json
  title: ''
  type: PostmanCollection
  url: collections/Viator-Basic-Access-Affiliate-API-v2.postman_collection.json
- group: build
  href: https://artifacts.apis.io/viator/collections/Viator-Affiliate-API-v2.postman_collection.json
  title: ''
  type: PostmanCollection
  url: collections/Viator-Affiliate-API-v2.postman_collection.json
- group: build
  href: https://artifacts.apis.io/viator/collections/Viator-Affiliate-Booking-API-v2.postman_collection.json
  title: ''
  type: PostmanCollection
  url: collections/Viator-Affiliate-Booking-API-v2.postman_collection.json
- group: build
  href: https://artifacts.apis.io/viator/collections/Viator-Merchant-API-v2.postman_collection.json
  title: ''
  type: PostmanCollection
  url: collections/Viator-Merchant-API-v2.postman_collection.json
- group: docs
  title: ''
  type: APIReference
  url: https://docs.viator.com/partner-api/technical/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://partnerresources.viator.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://partnerresources.viator.com/travel-commerce/affiliate/basic-access/golden-path/
- group: commercial
  title: ''
  type: Pricing
  url: https://partnerresources.viator.com/travel-commerce/levels-of-access/
- group: start
  title: ''
  type: SignUp
  url: https://partners.viator.com/signup?mcid=66150&program=affiliate
- group: start
  title: ''
  type: Login
  url: https://partners.viator.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.viator.com/support/termsAndConditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.viator.com/support/privacyPolicy
- group: design
  href: https://artifacts.apis.io/viator/conventions/viator-conventions.yml
  title: ''
  type: Conventions
  url: conventions/viator-conventions.yml
- group: design
  href: https://artifacts.apis.io/viator/conventions/viator-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/viator-conventions.yml
- group: design
  href: https://artifacts.apis.io/viator/errors/viator-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/viator-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/viator/rate-limits/viator-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/viator-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/viator/lifecycle/viator-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/viator-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.viator.com/partner-api/technical/#section/Localization/API-versioning-strategy
- group: operate
  href: https://artifacts.apis.io/viator/changelog/viator-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/viator-changelog.yml
- group: design
  href: https://artifacts.apis.io/viator/conformance/viator-conformance.yml
  title: ''
  type: Conformance
  url: conformance/viator-conformance.yml
- group: design
  href: https://artifacts.apis.io/viator/data-model/viator-data-model.yml
  title: ''
  type: DataModel
  url: data-model/viator-data-model.yml
- group: start
  href: https://artifacts.apis.io/viator/sandbox/viator-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/viator-sandbox.yml
- group: build
  href: https://artifacts.apis.io/viator/packages/viator-packages.yml
  title: ''
  type: Packages
  url: packages/viator-packages.yml
- group: design
  href: https://artifacts.apis.io/viator/components/viator-components.yml
  title: ''
  type: Components
  url: components/viator-components.yml
- group: design
  href: https://artifacts.apis.io/viator/asyncapi/viator-events.yml
  title: ''
  type: Webhooks
  url: asyncapi/viator-events.yml
- group: agent
  href: https://artifacts.apis.io/viator/mcp/viator-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/viator-mcp.yml
- group: build
  href: https://artifacts.apis.io/viator/mcp/viator-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/viator-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/viator/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/viator/llms/viator-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/viator-llms.txt
- group: other
  href: https://artifacts.apis.io/viator/overlays/viator-partner-api-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/viator-partner-api-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/viator/overlays/viator-reservation-system-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/viator-reservation-system-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/viator/overlays/viator-merchant-api-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/viator-merchant-api-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/viator/overlays/viator-affiliate-api-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/viator-affiliate-api-v1-overlay.yaml
- group: operate
  href: https://artifacts.apis.io/viator/deprecation/viator-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/viator-deprecation-policy.yml
created: '2026-07-28'
description: 'Viator is a Tripadvisor company and the largest online marketplace for tours, activities and travel experiences, headquartered in the United States and listing more than 300,000 bookable products across roughly 2,500 destinations. It sits on the demand side of the travel distribution chain as an aggregator and reseller of third-party operator inventory, and on the supply side as the channel counterparty that tour operators'' reservation systems connect into. Its API posture is unusually open for travel: the full Viator Partner API v2 OpenAPI, the legacy v1 affiliate and merchant specifications, the Viator Reservation System (supplier) API and four Postman collections are all published without a login at docs.viator.com, and Basic Access affiliate keys are issued self-serve at no cost on account creation. Everything beyond that is gated - Full Access, Full Access plus Booking, Merchant and supplier connectivity all require qualification by Viator and, for transactional integrations,
  passing a two-part front-end and back-end certification. No open travel standard is referenced anywhere in the specifications: the contract is entirely Viator-proprietary, product identifiers are Viator-internal, and partners are contractually required to prevent search engines indexing Viator reviews and unique content.'
image: https://partnerresources.viator.com/wp-content/uploads/2023/08/V-logo_Green.png
layout: provider
modified: '2026-09-16'
name: Viator
nav: Providers
network: true
overview: 'Viator publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Attraction services API, Attractions API, Auxiliary API, and 14 more. Tagged areas include Travel, United States, Tours and Activities, Experience, and OTA.


  The Viator catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Viator''s developer surface includes authentication, documentation, developer portal, support, engineering blog, API reference, getting-started guide, and 37 more developer resources.'
random_paper: 17
rate_limits:
- limit_count: 0
  name: Viator Rate Limits
  slug: viator-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Viator API Rules
  rule_count: 62
  severity_counts:
    error: 45
    hint: 0
    info: 7
    warn: 10
  slug: viator-rules
score:
  band: developing
  composite: 47.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 15.1
      score: 18.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.19
  coverage:
    artifact_dirs: 33
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 57.1
    developer_ergonomics: 61.0
    discoverability: 71.4
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 82.4
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.6
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/viator/viator-2026-08-17T082742.png
security:
- kind: authentication
  name: Viator Authentication
  slug: viator-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Viator Domain Security
  slug: viator-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: Amend, cancel and reconcile Viator bookings
  slug: viator-amend-cancel-and-reconcile
- name: Book a multi-item Viator cart and tokenise payment
  slug: viator-cart-booking-and-payment
- name: Ingest and maintain the Viator product catalogue
  slug: viator-ingest-product-catalogue
- name: Implement Viator reservation-system connectivity (supplier side)
  slug: viator-reservation-system-connectivity
- name: Search, check availability and complete a Viator booking
  slug: viator-search-and-book
slug: viator
tags:
- Travel
- United States
- Tours and Activities
- Experience
- OTA
- Booking
- Distribution
- Marketplace
- Affiliates
- Hospitality
website: https://www.viator.com/
---
