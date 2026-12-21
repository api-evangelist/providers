---
access_model:
  confidence: low
  gated_conflict: 'x-api-posture: private but 19 published API entries'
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
  band: agent-ready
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.6
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 33
  human_in_the_loop: 0
  name: Webjet Agentic Access
  operation_count: 42
  slug: webjet-agentic-access
  summary_line: 42 operations · 33 acting
api_count: 17
apis:
- description: DataStream is a separately-credentialled Trip Ninja product with its own documentation section (setup, authentication, integration lifecycle) and its own public Postman collection. It uses the same To
  name: Trip Ninja DataStream API
  slug: tripninja-datastream-api
- baseURL: https://sandbox.tripninja.io
  baseurl_source: declared
  description: The Book API from Webjet — 5 operation(s) for book.
  name: Webjet Book API
  slug: webjet-book-api
- baseURL: https://sandbox.tripninja.io
  baseurl_source: declared
  description: The Booking API from Webjet — 1 operation(s) for booking.
  name: Webjet Booking API
  slug: webjet-booking-api
- baseURL: https://sandbox.tripninja.io
  baseurl_source: declared
  description: The Cancel API from Webjet — 1 operation(s) for cancel.
  name: Webjet Cancel API
  slug: webjet-cancel-api
- baseURL: https://sandbox.tripninja.io
  baseurl_source: declared
  description: The Details API from Webjet — 1 operation(s) for details.
  name: Webjet Details API
  slug: webjet-details-api
- baseURL: https://sandbox.tripninja.io
  baseurl_source: declared
  description: The Generate Solutions API from Webjet — 3 operation(s) for generate solutions.
  name: Webjet Generate Solutions API
  slug: webjet-generate-solutions-api
- baseURL: https://sandbox.tripninja.io
  baseurl_source: declared
  description: The Get Searches API from Webjet — 3 operation(s) for get searches.
  name: Webjet Get Searches API
  slug: webjet-get-searches-api
- baseURL: https://sandbox.tripninja.io
  baseurl_source: declared
  description: The Msdp API from Webjet — 8 operation(s) for msdp.
  name: Webjet Msdp API
  slug: webjet-msdp-api
- baseURL: https://sandbox.tripninja.io
  baseurl_source: declared
  description: The Pre Booking API from Webjet — 1 operation(s) for pre booking.
  name: Webjet Pre Booking API
  slug: webjet-pre-booking-api
- baseURL: https://sandbox.tripninja.io
  baseurl_source: declared
  description: The Price API from Webjet — 3 operation(s) for price.
  name: Webjet Price API
  slug: webjet-price-api
- baseURL: https://sandbox.tripninja.io
  baseurl_source: declared
  description: The Queue API from Webjet — 1 operation(s) for queue.
  name: Webjet Queue API
  slug: webjet-queue-api
- baseURL: https://sandbox.tripninja.io
  baseurl_source: declared
  description: The Report API from Webjet — 4 operation(s) for report.
  name: Webjet Report API
  slug: webjet-report-api
- baseURL: https://sandbox.tripninja.io
  baseurl_source: declared
  description: The Results API from Webjet — 1 operation(s) for results.
  name: Webjet Results API
  slug: webjet-results-api
- baseURL: https://sandbox.tripninja.io
  baseurl_source: declared
  description: The Rules API from Webjet — 1 operation(s) for rules.
  name: Webjet Rules API
  slug: webjet-rules-api
- baseURL: https://sandbox.tripninja.io
  baseurl_source: declared
  description: The Search API from Webjet — 3 operation(s) for search.
  name: Webjet Search API
  slug: webjet-search-api
- baseURL: https://sandbox.tripninja.io
  baseurl_source: declared
  description: The Super Trip API from Webjet — 2 operation(s) for super trip.
  name: Webjet Super Trip API
  slug: webjet-super-trip-api
- baseURL: https://sandbox.tripninja.io
  baseurl_source: declared
  description: The Ticket API from Webjet — 1 operation(s) for ticket.
  name: Webjet Ticket API
  slug: webjet-ticket-api
- baseURL: https://sandbox.tripninja.io
  baseurl_source: declared
  description: The Ticketing API from Webjet — 1 operation(s) for ticketing.
  name: Webjet Ticketing API
  slug: webjet-ticketing-api
- baseURL: https://sandbox.tripninja.io
  baseurl_source: declared
  description: The Admin panel API from Webjet — 1 operation(s) for admin panel.
  name: Webjet Admin panel API
  slug: webjet-admin-panel-api
arazzos:
- description: The Trip Ninja reporting loop. These operations do not book or cancel anything with an airline — they report to Trip Ninja what your platform already did, which is what drives billing and the machine-
  name: Trip Ninja — report price confirmation, booking, ticketing and cancellation
  slug: webjet-tripninja-report-and-cancel
- description: End-to-end flight retailing against the Trip Ninja surface published in Trip Ninja's own GitHub documentation repository (https://github.com/trip-ninja-inc/trip_ninja_api_docs, last updated 2023-12-14
  name: Trip Ninja — search, confirm price, book and ticket
  slug: webjet-tripninja-search-price-book-ticket
artifact_total: 44
collections:
- collection_type: open
  name: Trip Ninja API Documentation
  slug: open-webjet-tripninja-adminpanel-refresh-token
- collection_type: open
  name: Trip Ninja API Documentation
  slug: open-webjet-tripninja-farestructure-generate-solutions
- collection_type: open
  name: Trip Ninja API Documentation
  slug: open-webjet-tripninja-farestructure-get-searches
- collection_type: open
  name: Trip Ninja API Documentation
  slug: open-webjet-tripninja-farestructure-report-book
- collection_type: open
  name: Trip Ninja API Documentation
  slug: open-webjet-tripninja-farestructure-report-cancel
- collection_type: open
  name: Trip Ninja API Documentation
  slug: open-webjet-tripninja-hotels
- collection_type: open
  name: Trip Ninja Endpoint Documentation
  slug: open-webjet-tripninja-pricing-booking
- collection_type: open
  name: Trip Ninja API Documentation
  slug: open-webjet-tripninja-smartflights-generate-solutions
- collection_type: open
  name: Trip Ninja API Documentation
  slug: open-webjet-tripninja-smartflights-get-searches
- collection_type: open
  name: Trip Ninja API Documentation
  slug: open-webjet-tripninja-smartflights-report-book
- collection_type: open
  name: Trip Ninja API Documentation
  slug: open-webjet-tripninja-smartflights-report-cancel
- collection_type: open
  name: Trip Ninja API Documentation
  slug: open-webjet-tripninja-v2-booking
- collection_type: open
  name: Trip Ninja API Documentation
  slug: open-webjet-tripninja-virtual-interlining-generate-solutions
- collection_type: open
  name: Trip Ninja API Documentation
  slug: open-webjet-tripninja-virtual-interlining-get-searches
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.webjetgroup.com/news/rss.xml
- group: other
  href: https://artifacts.apis.io/webjet/capabilities/webjet-capability-edges.yml
  title: Webjet Business Capability Map
  type: CapabilityMap
  url: capabilities/webjet-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/trip-ninja-inc/trip_ninja_api_docs/issues
- group: other
  href: https://artifacts.apis.io/webjet/overlays/webjet-smartflights-get-searches-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/webjet-smartflights-get-searches-overlay.yaml
- group: other
  href: https://artifacts.apis.io/webjet/overlays/webjet-smartflights-generate-solutions-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/webjet-smartflights-generate-solutions-overlay.yaml
- group: other
  href: https://artifacts.apis.io/webjet/overlays/webjet-smartflights-report-book-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/webjet-smartflights-report-book-overlay.yaml
- group: other
  href: https://artifacts.apis.io/webjet/overlays/webjet-smartflights-report-cancel-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/webjet-smartflights-report-cancel-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/webjet/skills/webjet-tripninja-search-and-construct.md
  title: ''
  type: AgentSkill
  url: skills/webjet-tripninja-search-and-construct.md
- group: agent
  href: https://artifacts.apis.io/webjet/skills/webjet-tripninja-report-booking-and-cancellation.md
  title: ''
  type: AgentSkill
  url: skills/webjet-tripninja-report-booking-and-cancellation.md
- group: other
  href: https://artifacts.apis.io/webjet/overlays/webjet-adminpanel-refresh-token-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/webjet-adminpanel-refresh-token-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/webjet/skills/webjet-tripninja-rotate-access-token.md
  title: ''
  type: AgentSkill
  url: skills/webjet-tripninja-rotate-access-token.md
- group: other
  href: https://artifacts.apis.io/webjet/overlays/webjet-farestructure-get-searches-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/webjet-farestructure-get-searches-overlay.yaml
- group: other
  href: https://artifacts.apis.io/webjet/overlays/webjet-farestructure-generate-solutions-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/webjet-farestructure-generate-solutions-overlay.yaml
- group: other
  href: https://artifacts.apis.io/webjet/overlays/webjet-farestructure-report-book-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/webjet-farestructure-report-book-overlay.yaml
- group: other
  href: https://artifacts.apis.io/webjet/overlays/webjet-farestructure-report-cancel-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/webjet-farestructure-report-cancel-overlay.yaml
- group: other
  href: https://artifacts.apis.io/webjet/overlays/webjet-virtual-interlining-get-searches-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/webjet-virtual-interlining-get-searches-overlay.yaml
- group: other
  href: https://artifacts.apis.io/webjet/overlays/webjet-virtual-interlining-generate-solutions-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/webjet-virtual-interlining-generate-solutions-overlay.yaml
- group: other
  href: https://artifacts.apis.io/webjet/overlays/webjet-flights-core-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/webjet-flights-core-overlay.yaml
- group: other
  href: https://artifacts.apis.io/webjet/overlays/webjet-pricing-booking-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/webjet-pricing-booking-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/webjet/skills/webjet-tripninja-price-book-and-ticket.md
  title: ''
  type: AgentSkill
  url: skills/webjet-tripninja-price-book-and-ticket.md
- group: other
  href: https://artifacts.apis.io/webjet/overlays/webjet-hotels-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/webjet-hotels-overlay.yaml
- group: other
  href: https://artifacts.apis.io/webjet/overlays/webjet-msdp-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/webjet-msdp-overlay.yaml
- group: other
  href: https://artifacts.apis.io/webjet/overlays/webjet-v2-core-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/webjet-v2-core-overlay.yaml
- group: other
  href: https://artifacts.apis.io/webjet/overlays/webjet-v2-booking-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/webjet-v2-booking-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/webjet/agentic-access/webjet-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/webjet-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/webjet/security/webjet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/webjet-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/webjet/authentication/webjet-authentication.yml
  title: ''
  type: Authentication
  url: authentication/webjet-authentication.yml
- group: design
  href: https://artifacts.apis.io/webjet/conventions/webjet-conventions.yml
  title: ''
  type: Conventions
  url: conventions/webjet-conventions.yml
- group: design
  href: https://artifacts.apis.io/webjet/errors/webjet-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/webjet-error-codes.yml
- group: operate
  href: https://artifacts.apis.io/webjet/rate-limits/webjet-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/webjet-rate-limits.yml
- group: start
  href: https://artifacts.apis.io/webjet/sandbox/webjet-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/webjet-sandbox.yml
- group: design
  href: https://artifacts.apis.io/webjet/lifecycle/webjet-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/webjet-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/webjet/conformance/webjet-conformance.yml
  title: ''
  type: Conformance
  url: conformance/webjet-conformance.yml
- group: design
  href: https://artifacts.apis.io/webjet/data-model/webjet-data-model.yml
  title: ''
  type: DataModel
  url: data-model/webjet-data-model.yml
- group: build
  href: https://artifacts.apis.io/webjet/packages/webjet-packages.yml
  title: ''
  type: Packages
  url: packages/webjet-packages.yml
- group: build
  href: https://artifacts.apis.io/webjet/packages/webjet-packages.yml
  title: ''
  type: SDKs
  url: packages/webjet-packages.yml
- group: agent
  href: https://artifacts.apis.io/webjet/well-known/webjet-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/webjet-well-known.yml
- group: agent
  href: https://artifacts.apis.io/webjet/mcp/webjet-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/webjet-mcp.yml
- group: build
  href: https://artifacts.apis.io/webjet/mcp/webjet-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/webjet-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/webjet/llms/webjet-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/webjet-llms.txt
- group: agent
  href: https://artifacts.apis.io/webjet/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://devhub.tripninja.io/
- group: docs
  title: ''
  type: APIReference
  url: https://devhub.tripninja.io/smartflights/get-searches/
- group: start
  title: ''
  type: GettingStarted
  url: https://devhub.tripninja.io/sdk/quick-start-guide/
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/tripninjadevteam/trip-ninja-public/overview
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tripninja.io/pricing
- group: start
  title: ''
  type: Login
  url: https://app.tripninja.io
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/trip-ninja-inc
- group: company
  title: ''
  type: Blog
  url: https://www.tripninja.io/blog
- group: company
  title: ''
  type: Website
  url: https://www.webjetgroup.com/
- group: docs
  title: ''
  type: Documentation
  url: https://devhub.tripninja.io/
- group: start
  title: ''
  type: Portal
  url: https://app.tripninja.io
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Webjet
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/webjet-group
- group: company
  title: ''
  type: Blog
  url: https://www.webjetgroup.com/news/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tripninja.io/legal/qt-tc
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tripninja.io/legal/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://www.tripninja.io/legal/gdpr
- group: commercial
  title: ''
  type: DataProcessingAgreement
  url: https://www.tripninja.io/legal/data-processing
- group: operate
  title: ''
  type: Support
  url: https://www.tripninja.io/contact
- group: company
  title: ''
  type: Website
  url: https://www.tripninja.io/
- group: company
  title: ''
  type: Website
  url: https://www.motorhomerepublic.com/
- group: company
  title: ''
  type: Website
  url: https://www.airportrentals.com/
- group: commercial
  href: https://artifacts.apis.io/webjet/terms/webjet-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/webjet-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/webjet/privacy/webjet-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/webjet-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/webjet/compliance/webjet-compliance.yml
  title: ''
  type: Attestations
  url: compliance/webjet-compliance.yml
- group: other
  href: https://artifacts.apis.io/webjet/eligibility/webjet-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/webjet-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/webjet/ai-preferences/webjet-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/webjet-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/webjet/data-license/webjet-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/webjet-data-license.yml
created: '2026-07-28'
description: 'Webjet Group Limited (ASX: WJL) is the Australian consumer travel company created when Webjet Limited demerged in September 2024 — the B2C half, while the B2B WebBeds bed bank went to Web Travel Group (ASX: WEB). It operates Webjet OTA (webjet.com.au / webjet.co.nz), which the company describes as the number one online travel agency position in Australia and New Zealand; the GoSee vehicle-rental brands Airport Rentals and Motorhome Republic; and Trip Ninja, a travel-technology business selling flight-construction software to other travel platforms. Webjet sits downstream of airline distribution — it resells airline content sourced through GDS and NDC connections rather than owning inventory, and holds ATIA/ATAS accreditation A17325 with an IATA accredited agent entity (Webjet Marketing). Its API posture is honestly lopsided: the consumer brands publish no developer documentation and no public API at all (developer/api/docs subdomains do not resolve; www.webjet.com.au returns
  403 to non-browser clients), while the group''s only public API surface is Trip Ninja''s: the SmartFlights developer hub at devhub.tripninja.io, with eleven OpenAPI 3.0.0 documents rendered in-page, plus six further OpenAPI 3.0.0 documents published in Trip Ninja''s own GitHub organisation (trip-ninja-inc/trip_ninja_api_docs) covering flights core, pricing/booking/ ticketing, hotels, MSDP dynamic packaging and the v2 legacy surface. Seventeen specifications in all, and two Apache-2.0 client libraries on PyPI and NuGet. Docs are freely readable but access is zero self-serve: production use requires a commercial agreement, Trip Ninja-issued admin panel credentials, IP allow-listing and a certification pass, every API host returns 403 to a non-allow-listed IP, and no data-export operation is published.'
layout: provider
modified: '2026-10-06'
name: Webjet
nav: Providers
network: true
overview: 'Webjet publishes 17 API contracts, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Trip Ninja DataStream API, Book API, Booking API, and 16 more. Tagged areas include Travel, Australia, OTA, Aviation, and Booking.


  The Webjet catalog on APIs.io includes 1 Spectral governance ruleset.


  Webjet''s developer surface includes authentication, sandbox, API reference, getting-started guide, pricing, engineering blog, documentation, and 62 more developer resources.'
random_paper: 1
rate_limits:
- limit_count: 1
  name: Webjet Rate Limits
  slug: webjet-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Webjet API Rules
  rule_count: 43
  severity_counts:
    error: 34
    hint: 0
    info: 2
    warn: 7
  slug: webjet-rules
score:
  band: developing
  composite: 41.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.34
  coverage:
    artifact_dirs: 33
    catalog_earned: 45.5
    catalog_earned_first_party: 8.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 49.6
    developer_ergonomics: 34.3
    discoverability: 58.9
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    - new-zealand
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/webjet/webjet-2026-08-17T082854.png
security:
- kind: authentication
  name: Webjet Authentication
  slug: webjet-authentication
  summary_line: http/apiKey · 3 schemes
- kind: domain-security
  name: Webjet Domain Security
  slug: webjet-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Trip Ninja — price, book, queue and ticket (GitHub-published surface)
  slug: webjet-tripninja-price-book-and-ticket
- name: Trip Ninja SmartFlights — report a booking and a cancellation
  slug: webjet-tripninja-report-booking-and-cancellation
- name: Trip Ninja — rotate the 90-day access token
  slug: webjet-tripninja-rotate-access-token
- name: Trip Ninja SmartFlights — search and construct itineraries
  slug: webjet-tripninja-search-and-construct
slug: webjet
tags:
- Travel
- Australia
- OTA
- Aviation
- Booking
- Distribution
- Flight Search
- Car Rental
- New Zealand
- Travel Technology
website: https://www.webjetgroup.com/
---
