---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 50.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 484
  human_in_the_loop: 20
  name: Nyuchi Africa Agentic Access
  operation_count: 1008
  slug: nyuchi-com-agentic-access
  summary_line: 1008 operations · 484 acting · 20 human-in-the-loop
api_count: 2
apis:
- description: Nyuchi API provides endpoints for the platform services as documented on the developer docs site.
  name: Nyuchi API
  slug: nyuchi-api
- description: Platform administration. Requires admin role.
  name: Nyuchi Africa Admin API
  slug: nyuchi-com-admin-api
- description: The ai API from Nyuchi Africa — 6 operation(s) for ai.
  name: Nyuchi Africa AI API
  slug: nyuchi-com-ai-api
- description: Aggregate analytics and insights for events, circles, the community and the platform (k-anonymous, k=5), and view counting. MongoDB or Doris (ANALYTICS_ENGINE); never a person.
  name: Nyuchi Africa Analytics API
  slug: nyuchi-com-analytics-api
- description: The app-keys API from Nyuchi Africa — 2 operation(s) for app-keys.
  name: Nyuchi Africa App Keys API
  slug: nyuchi-com-app-keys-api
- description: Expert and business partner application pipelines.
  name: Nyuchi Africa Applications API
  slug: nyuchi-com-applications-api
- description: Authentication pipeline — WorkOS AuthKit hosted login, session exchange, and platform JWT minting.
  name: Nyuchi Africa Auth API
  slug: nyuchi-com-auth-api
- description: The auth-apps API from Nyuchi Africa — 3 operation(s) for auth-apps.
  name: Nyuchi Africa Auth Apps API
  slug: nyuchi-com-auth-apps-api
- description: The calendars API from Nyuchi Africa — 1 operation(s) for calendars.
  name: Nyuchi Africa Calendars API
  slug: nyuchi-com-calendars-api
- description: Real-time messaging backbone — conversations, messages, reactions, read receipts (campfire database).
  name: Nyuchi Africa Campfire API
  slug: nyuchi-com-campfire-api
- description: 'Mukoko Circles — communities: membership, posts, comments, reactions, moderation, the home feed, public discovery (circles database). The API is the only writer.'
  name: Nyuchi Africa Circles API
  slug: nyuchi-com-circles-api
- description: BushTrade commerce — products, offers, businesses, inquiries (mukoko_bushtrade_db).
  name: Nyuchi Africa Commerce API
  slug: nyuchi-com-commerce-api
- description: Creative work CRUD and publishing pipeline.
  name: Nyuchi Africa Content API
  slug: nyuchi-com-content-api
- description: CouchDB session management for PouchDB sync.
  name: Nyuchi Africa Couchdb API
  slug: nyuchi-com-couchdb-api
- description: Dashboard stats and the caller's own activity log.
  name: Nyuchi Africa Dashboard API
  slug: nyuchi-com-dashboard-api
- description: API key provisioning — create, list, revoke, and rotate API keys for developer integrations.
  name: Nyuchi Africa Developer API
  slug: nyuchi-com-developer-api
- description: 'Household displays paired through RFC 8628: the device authorization and token endpoints (internal key), household device management (person), and the device''s own reads (device token).'
  name: Nyuchi Africa Devices API
  slug: nyuchi-com-devices-api
- description: Local business directory.
  name: Nyuchi Africa Directory API
  slug: nyuchi-com-directory-api
- description: Public organization trust profiles and verification status (read-only, distinct from the internal `organization` management namespace).
  name: Nyuchi Africa Entities API
  slug: nyuchi-com-entities-api
- description: Mukoko Events event management (platform DB).
  name: Nyuchi Africa Events API
  slug: nyuchi-com-events-api
- description: Family units — Apple Family Sharing model with roles (admin, parent, child, member) and CouchDB sync.
  name: Nyuchi Africa Family API
  slug: nyuchi-com-family-api
- description: Service health checks and API root metadata.
  name: Nyuchi Africa Health API
  slug: nyuchi-com-health-api
- description: Person record management — profile CRUD, multi-tenancy context (families + organizations).
  name: Nyuchi Africa Identity API
  slug: nyuchi-com-identity-api
- description: The person's Nyuchi licences (list, reveal, roll, revoke), served by the licence server.
  name: Nyuchi Africa Licences API
  slug: nyuchi-com-licences-api
- description: Mukoko Lingo learning surface — phrases, languages, study sessions (mukoko_lingo_db).
  name: Nyuchi Africa Lingo API
  slug: nyuchi-com-lingo-api
- description: Vehicle bookings, drivers, fleet (nyuchi_logistics_db).
  name: Nyuchi Africa Logistics API
  slug: nyuchi-com-logistics-api
- description: Media uploads to Cloudflare R2.
  name: Nyuchi Africa Media API
  slug: nyuchi-com-media-api
- description: News articles, journalists, organisations and engagement (mukoko_news_db).
  name: Nyuchi Africa News API
  slug: nyuchi-com-news-api
- description: 'The platform inbox: a person''s own notifications, and publishing for first-party services (notifications:publish). Web push: a person''s browser subscriptions and alert preferences, and the alert sende'
  name: Nyuchi Africa Notifications API
  slug: nyuchi-com-notifications-api
- description: The nyuchi-ai API from Nyuchi Africa — 2 operation(s) for nyuchi-ai.
  name: Nyuchi Africa Nyuchi AI API
  slug: nyuchi-com-nyuchi-ai-api
- description: The nyuchi-pay API from Nyuchi Africa — 10 operation(s) for nyuchi-pay.
  name: Nyuchi Africa Nyuchi Pay API
  slug: nyuchi-com-nyuchi-pay-api
- description: The oidc API from Nyuchi Africa — 3 operation(s) for oidc.
  name: Nyuchi Africa Oidc API
  slug: nyuchi-com-oidc-api
- description: The open-data API from Nyuchi Africa — 3 operation(s) for open-data.
  name: Nyuchi Africa Open Data API
  slug: nyuchi-com-open-data-api
- description: Organizations — Google Workspace model with roles (owner, admin, employee, member) and CouchDB sync.
  name: Nyuchi Africa Organization API
  slug: nyuchi-com-organization-api
- description: Payments backend — wallet, tokens, gateway sub-routes (nyuchi_pay_db).
  name: Nyuchi Africa Pay API
  slug: nyuchi-com-pay-api
- description: Fiat on/off-ramps under /v1/pay/gateway.
  name: Nyuchi Africa Pay Gateway API
  slug: nyuchi-com-pay-gateway-api
- description: Token lifecycle (MIT / MXT / NST) under /v1/pay/tokens.
  name: Nyuchi Africa Pay Tokens API
  slug: nyuchi-com-pay-tokens-api
- description: User wallets and balances under /v1/pay/wallet.
  name: Nyuchi Africa Pay Wallet API
  slug: nyuchi-com-pay-wallet-api
- description: Unified submission tracking.
  name: Nyuchi Africa Pipeline API
  slug: nyuchi-com-pipeline-api
- description: 'Community-contributed places and destinations (platform DB). One key-only route sits beside them: `POST /places/resolve` for the weather backend (`places:resolve`), which decides whether a place a per'
  name: Nyuchi Africa Places API
  slug: nyuchi-com-places-api
- description: The schemas API from Nyuchi Africa — 1 operation(s) for schemas.
  name: Nyuchi Africa Schemas API
  slug: nyuchi-com-schemas-api
- description: Enterprise search via Apache Doris with Supabase fallback.
  name: Nyuchi Africa Search API
  slug: nyuchi-com-search-api
- description: The shamwari API from Nyuchi Africa — 5 operation(s) for shamwari.
  name: Nyuchi Africa Shamwari API
  slug: nyuchi-com-shamwari-api
- description: 'Community weather stations (StationKit): register a station (the ingest key is shown once), list yours, read a station''s status, log manual readings, rotate the key, claim a community station. A stati'
  name: Nyuchi Africa Stations API
  slug: nyuchi-com-stations-api
- description: Travel business listings.
  name: Nyuchi Africa Travel API
  slug: nyuchi-com-travel-api
- description: Ubuntu philosophy scoring and leaderboards.
  name: Nyuchi Africa Ubuntu API
  slug: nyuchi-com-ubuntu-api
- description: The verification API from Nyuchi Africa — 17 operation(s) for verification.
  name: Nyuchi Africa Verification API
  slug: nyuchi-com-verification-api
- description: Weather and forecast surface (station network, observations, CAP alerts).
  name: Nyuchi Africa Weather API
  slug: nyuchi-com-weather-api
- description: The workspaces API from Nyuchi Africa — 1 operation(s) for workspaces.
  name: Nyuchi Africa Workspaces API
  slug: nyuchi-com-workspaces-api
artifact_total: 68
common:
- group: other
  href: https://artifacts.apis.io/nyuchi-com/capabilities/nyuchi-com-capability-edges.yml
  title: Nyuchi Africa Business Capability Map
  type: CapabilityMap
  url: capabilities/nyuchi-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/nyuchi-com/agentic-access/nyuchi-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nyuchi-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/nyuchi-com/rate-limits/nyuchi-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nyuchi-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nyuchi-com/plans/nyuchi-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nyuchi-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nyuchi-com/rules/nyuchi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/nyuchi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/nyuchi-com/json-ld/nyuchi-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nyuchi-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/nyuchi-com/vocabulary/nyuchi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nyuchi-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/nyuchi-com/data-model/nyuchi-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nyuchi-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/nyuchi-com/conventions/nyuchi-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/nyuchi-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/nyuchi-com/conventions/nyuchi-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nyuchi-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/nyuchi-com/authentication/nyuchi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nyuchi-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/nyuchi-com/errors/nyuchi-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nyuchi-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nyuchi-com/conformance/nyuchi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nyuchi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nyuchi-com/llms/nyuchi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nyuchi-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/nyuchi-com/mcp/nyuchi-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nyuchi-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/nyuchi-com/well-known/nyuchi-com-tools-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nyuchi-com-tools-security.txt
- group: auth
  href: https://artifacts.apis.io/nyuchi-com/well-known/nyuchi-com-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nyuchi-com-support-security.txt
- group: auth
  href: https://artifacts.apis.io/nyuchi-com/well-known/nyuchi-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nyuchi-com-security.txt
- group: auth
  href: https://artifacts.apis.io/nyuchi-com/well-known/nyuchi-com-platform-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nyuchi-com-platform-security.txt
- group: auth
  href: https://artifacts.apis.io/nyuchi-com/well-known/nyuchi-com-nyuchi-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nyuchi-com-nyuchi-security.txt
- group: auth
  href: https://artifacts.apis.io/nyuchi-com/well-known/nyuchi-com-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nyuchi-com-docs-security.txt
- group: auth
  href: https://artifacts.apis.io/nyuchi-com/well-known/nyuchi-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nyuchi-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/nyuchi-com/well-known/nyuchi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nyuchi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/nyuchi-com/hosts/nyuchi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nyuchi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/nyuchi-com/vendors/nyuchi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nyuchi-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nyuchi.com/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://support.nyuchi.com/en/
- group: auth
  title: ''
  type: Security
  url: https://www.nyuchi.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nyuchi.com/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.nyuchi.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.nyuchi.com/press
- group: start
  title: ''
  type: Login
  url: https://platform.nyuchi.com/sign-in
- group: other
  title: ''
  type: Leadership
  url: https://www.nyuchi.com/team
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nyuchi
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.nyuchi.com/playbooks/releases/
- group: company
  title: ''
  type: Blog
  url: https://www.nyuchi.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.nyuchi.com/platform/quickstart
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.nyuchi.com</code
- group: auth
  href: https://artifacts.apis.io/nyuchi-com/scopes/nyuchi-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/nyuchi-com-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.nyuchi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nyuchi.com/
- group: auth
  href: https://artifacts.apis.io/nyuchi-com/security/nyuchi-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nyuchi-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nyuchi-com/security/nyuchi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nyuchi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nyuchi.com/
created: '2026-11-20'
description: Nyuchi Africa provides infrastructure platforms, products and services across Africa. It powers the Mukoko platform and offers API and console, open toolkit Mzizi, learning tools, weather stations, medical software, web services, payment gateway, mobile device management, logistics, campus pass, and workspace tools. The company focuses on resilient, offline-capable solutions for schools, businesses, and developers.
image: https://www.nyuchi.com/og/index.png
json_schemas:
- name: DeliveryIn
  property_count: 11
  slug: nyuchi-com-delivery-in
- name: EventCreate
  property_count: 25
  slug: nyuchi-com-event-create
- name: PlaceCreate
  property_count: 57
  slug: nyuchi-com-place-create
- name: PlaceUpdate
  property_count: 59
  slug: nyuchi-com-place-update
- name: RegisteredOut
  property_count: 13
  slug: nyuchi-com-registered-out
- name: StationStatusOut
  property_count: 12
  slug: nyuchi-com-station-status-out
jsonld:
- class_count: 120
  name: Nyuchi Com Context
  property_count: 335
  slug: nyuchi-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.nyuchi.com.
  name: Nyuchi Africa MCP Server
  slug: nyuchi-com-mcp-yml
modified: '2026-11-20'
name: Nyuchi Africa
nav: Providers
network: true
overview: 'Nyuchi Africa publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 49 APIs, including Admin API, AI API, Analytics API, and 46 more. Tagged areas include Company, Infrastructure, Africa, Platform, and Open Source.


  The Nyuchi Africa catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Nyuchi Africa''s developer surface includes authentication, support, pricing, changelog, engineering blog, getting-started guide, documentation, and 37 more developer resources.'
plans:
- name: Nyuchi Africa Plans Pricing
  plan_count: 3
  slug: nyuchi-com-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 2
  name: Nyuchi Africa Rate Limits
  slug: nyuchi-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Nyuchi Africa API Rules
  rule_count: 66
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 15
  slug: nyuchi-com-rules
scopes:
- name: Nyuchi Africa Scopes
  scope_count: 51
  slug: nyuchi-com-scopes
  summary_line: 51 scopes · clientCredentials
score:
  band: strong
  composite: 65.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.1
      facet: regulatory
      mean: 15.1
      score: 42.4
      weight: 0.15
    - against: peer mean
      contribution: 9.29
      facet: upsert
      mean: 7.06
      score: 100.0
      weight: 0.1
    base: 52.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.8
  coverage:
    artifact_dirs: 28
    catalog_earned: 68.8
    catalog_earned_first_party: 20.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 57.6
    developer_ergonomics: 44.2
    discoverability: 80.0
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 65.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 48
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 42.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 100.0
security:
- kind: authentication
  name: Nyuchi Africa Authentication
  slug: nyuchi-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Nyuchi Africa Domain Security
  slug: nyuchi-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Nyuchi Africa Vulnerability Disclosure
  slug: nyuchi-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: nyuchi-com-create-and-retrieve-product
  slug: nyuchi-com-create-and-retrieve-product
  url: https://artifacts.apis.io/nyuchi-com/skills/nyuchi-com-create-and-retrieve-product.md
- name: nyuchi-com-pay-deposit-and-status
  slug: nyuchi-com-pay-deposit-and-status
  url: https://artifacts.apis.io/nyuchi-com/skills/nyuchi-com-pay-deposit-and-status.md
- name: nyuchi-com-publish-and-list-notifications
  slug: nyuchi-com-publish-and-list-notifications
  url: https://artifacts.apis.io/nyuchi-com/skills/nyuchi-com-publish-and-list-notifications.md
slug: nyuchi-com
tags:
- Company
- Infrastructure
- Africa
- Platform
- Open Source
website: https://www.nyuchi.com/
---
