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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 58.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 81
  human_in_the_loop: 1
  name: GetMyHotels Agentic Access
  operation_count: 115
  slug: getmyhotels-com-agentic-access
  summary_line: 115 operations · 81 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.getmyhotels.com
  baseurl_source: declared
  description: The account API from GetMyHotels — 5 operation(s) for account.
  name: GetMyHotels Account API
  slug: getmyhotels-com-account-api
- baseURL: https://api.getmyhotels.com
  baseurl_source: declared
  description: The admin API from GetMyHotels — 15 operation(s) for admin.
  name: GetMyHotels Admin API
  slug: getmyhotels-com-admin-api
- baseURL: https://api.getmyhotels.com
  baseurl_source: declared
  description: The app API from GetMyHotels — 1 operation(s) for app.
  name: GetMyHotels App API
  slug: getmyhotels-com-app-api
- baseURL: https://api.getmyhotels.com
  baseurl_source: declared
  description: The bookings API from GetMyHotels — 13 operation(s) for bookings.
  name: GetMyHotels Bookings API
  slug: getmyhotels-com-bookings-api
- baseURL: https://api.getmyhotels.com
  baseurl_source: declared
  description: The chat API from GetMyHotels — 14 operation(s) for chat.
  name: GetMyHotels Chat API
  slug: getmyhotels-com-chat-api
- baseURL: https://api.getmyhotels.com
  baseurl_source: declared
  description: The consents API from GetMyHotels — 1 operation(s) for consents.
  name: GetMyHotels Consents API
  slug: getmyhotels-com-consents-api
- baseURL: https://api.getmyhotels.com
  baseurl_source: declared
  description: The devices API from GetMyHotels — 2 operation(s) for devices.
  name: GetMyHotels Devices API
  slug: getmyhotels-com-devices-api
- baseURL: https://api.getmyhotels.com
  baseurl_source: declared
  description: The favorites API from GetMyHotels — 2 operation(s) for favorites.
  name: GetMyHotels Favorites API
  slug: getmyhotels-com-favorites-api
- baseURL: https://api.getmyhotels.com
  baseurl_source: declared
  description: The flights API from GetMyHotels — 1 operation(s) for flights.
  name: GetMyHotels Flights API
  slug: getmyhotels-com-flights-api
- baseURL: https://api.getmyhotels.com
  baseurl_source: declared
  description: The hotels API from GetMyHotels — 4 operation(s) for hotels.
  name: GetMyHotels Hotels API
  slug: getmyhotels-com-hotels-api
- baseURL: https://api.getmyhotels.com
  baseurl_source: declared
  description: The live-activities API from GetMyHotels — 2 operation(s) for live-activities.
  name: GetMyHotels Live Activities API
  slug: getmyhotels-com-live-activities-api
- baseURL: https://api.getmyhotels.com
  baseurl_source: declared
  description: The notifications API from GetMyHotels — 5 operation(s) for notifications.
  name: GetMyHotels Notifications API
  slug: getmyhotels-com-notifications-api
- baseURL: https://api.getmyhotels.com
  baseurl_source: declared
  description: The payment-methods API from GetMyHotels — 3 operation(s) for payment-methods.
  name: GetMyHotels Payment Methods API
  slug: getmyhotels-com-payment-methods-api
- baseURL: https://api.getmyhotels.com
  baseurl_source: declared
  description: The payments API from GetMyHotels — 6 operation(s) for payments.
  name: GetMyHotels Payments API
  slug: getmyhotels-com-payments-api
- baseURL: https://api.getmyhotels.com
  baseurl_source: declared
  description: The phone API from GetMyHotels — 2 operation(s) for phone.
  name: GetMyHotels Phone API
  slug: getmyhotels-com-phone-api
- baseURL: https://api.getmyhotels.com
  baseurl_source: declared
  description: The price-watches API from GetMyHotels — 7 operation(s) for price-watches.
  name: GetMyHotels Price Watches API
  slug: getmyhotels-com-price-watches-api
- baseURL: https://api.getmyhotels.com
  baseurl_source: declared
  description: The support API from GetMyHotels — 4 operation(s) for support.
  name: GetMyHotels Support API
  slug: getmyhotels-com-support-api
- baseURL: https://api.getmyhotels.com
  baseurl_source: declared
  description: The trips API from GetMyHotels — 8 operation(s) for trips.
  name: GetMyHotels Trips API
  slug: getmyhotels-com-trips-api
artifact_total: 27
common:
- group: other
  href: https://artifacts.apis.io/getmyhotels-com/capabilities/getmyhotels-com-capability-edges.yml
  title: GetMyHotels Business Capability Map
  type: CapabilityMap
  url: capabilities/getmyhotels-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/getmyhotels-com/agentic-access/getmyhotels-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/getmyhotels-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/getmyhotels-com/rules/getmyhotels-com-rules.yml
  title: ''
  type: Spectral
  url: rules/getmyhotels-com-rules.yml
- group: design
  href: https://artifacts.apis.io/getmyhotels-com/json-ld/getmyhotels-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/getmyhotels-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/getmyhotels-com/vocabulary/getmyhotels-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getmyhotels-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/getmyhotels-com/data-model/getmyhotels-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getmyhotels-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/getmyhotels-com/conventions/getmyhotels-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/getmyhotels-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/getmyhotels-com/conventions/getmyhotels-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/getmyhotels-com-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.getmyhotels.com/compliance
- group: design
  href: https://artifacts.apis.io/getmyhotels-com/errors/getmyhotels-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/getmyhotels-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/getmyhotels-com/conformance/getmyhotels-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getmyhotels-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getmyhotels-com/mcp/getmyhotels-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/getmyhotels-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/getmyhotels-com/well-known/getmyhotels-com-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/getmyhotels-com-status-security.txt
- group: auth
  href: https://artifacts.apis.io/getmyhotels-com/well-known/getmyhotels-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/getmyhotels-com-security.txt
- group: auth
  href: https://artifacts.apis.io/getmyhotels-com/well-known/getmyhotels-com-getmyhotels-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/getmyhotels-com-getmyhotels-security.txt
- group: agent
  href: https://artifacts.apis.io/getmyhotels-com/well-known/getmyhotels-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getmyhotels-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/getmyhotels-com/hosts/getmyhotels-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getmyhotels-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/getmyhotels-com/vendors/getmyhotels-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getmyhotels-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.getmyhotels.com/
- group: auth
  title: ''
  type: Security
  url: https://www.getmyhotels.com/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.getmyhotels.com/press
- group: start
  title: ''
  type: Login
  url: https://www.getmyhotels.com/sign-in
- group: docs
  title: ''
  type: Documentation
  url: https://www.getmyhotels.com/guides/best-time-to-visit-bali
- group: auth
  href: https://artifacts.apis.io/getmyhotels-com/authentication/getmyhotels-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getmyhotels-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/getmyhotels-com/security/getmyhotels-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/getmyhotels-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/getmyhotels-com/security/getmyhotels-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/getmyhotels-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/getmyhotels-com/security/getmyhotels-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getmyhotels-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getmyhotels.com/
- group: company
  title: ''
  type: Blog
  url: https://www.getmyhotels.com/blog
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.getmyhotels.com/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getmyhotels.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getmyhotels.com/privacy
created: '2026-11-10'
description: GetMyHotels is an AI-powered travel concierge that simplifies hotel booking by allowing users to describe their ideal stay in natural language. The platform searches real-time hotel inventories, presents options, and handles booking while continuously monitoring price changes. It offers a seamless experience across web and mobile apps, targeting travelers seeking personalized, automated hotel reservations.
image: https://www.getmyhotels.com/opengraph-image.png
json_schemas:
- name: AppStatus
  property_count: 1
  slug: getmyhotels-com-app-status
jsonld:
- class_count: 3
  name: Getmyhotels Com Context
  property_count: 2
  slug: getmyhotels-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.getmyhotels.com.
  name: GetMyHotels MCP Server
  slug: getmyhotels-com-mcp-yml
modified: '2026-11-10'
name: GetMyHotels
nav: Providers
network: true
overview: 'GetMyHotels publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Account API, Admin API, App API, and 15 more. Tagged areas include Company, Artificial Intelligence, Travel, Hotels, and Booking.


  The GetMyHotels catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  GetMyHotels'' developer surface includes documentation, authentication, engineering blog, and 29 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: GetMyHotels API Rules
  rule_count: 55
  severity_counts:
    error: 47
    hint: 0
    info: 4
    warn: 4
  slug: getmyhotels-com-rules
score:
  band: developing
  composite: 48.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 45.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.22
  coverage:
    artifact_dirs: 21
    catalog_earned: 53.2
    catalog_earned_first_party: 0.0
    catalog_gap: 61.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 70.9
    developer_ergonomics: 27.9
    discoverability: 80.0
    operational_transparency: 23.8
  previous_composite: 48.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 18
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/getmyhotels-com/getmyhotels-com-2026-12-08T212131.png
security:
- kind: authentication
  name: GetMyHotels Authentication
  slug: getmyhotels-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: GetMyHotels Domain Security
  slug: getmyhotels-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: GetMyHotels Vulnerability Disclosure
  slug: getmyhotels-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: GetMyHotels Trust Center
  slug: getmyhotels-com-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, GDPR
slug: getmyhotels-com
tags:
- Company
- Artificial Intelligence
- Travel
- Hotels
- Booking
- Concierge
website: https://www.getmyhotels.com/
---
