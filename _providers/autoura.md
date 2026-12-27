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
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The Autoura Experience API provides access to tourism content including cuisine guides, destination information, tour itineraries, local activities, and points of interest. Developers can integrate Au
  name: Autoura Experience API
  slug: autoura-api
- description: 'Autoura''s hosted remote Model Context Protocol server, the surface it builds for AI agents first. One endpoint carries two permission-scoped tool sets: a B2B set for brands, attractions, tour operator'
  name: Autoura MCP Server
  slug: autoura-mcp
artifact_total: 22
asyncapis:
- description: ''
  name: Autoura Webhooks
  slug: autoura-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/autoura/lifecycle/autoura-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/autoura-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/autoura/hosts/autoura-hosts.yml
  title: ''
  type: Hosts
  url: hosts/autoura-hosts.yml
- group: other
  href: https://artifacts.apis.io/autoura/vendors/autoura-vendors.yml
  title: ''
  type: Vendors
  url: vendors/autoura-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/autoura/finops/autoura-finops.yml
  title: ''
  type: FinOps
  url: finops/autoura-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.autoura.com/blog/
- group: auth
  href: https://artifacts.apis.io/autoura/security/autoura-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/autoura-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Autoura
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/autoura
- group: company
  title: ''
  type: Website
  url: https://www.autoura.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.autoura.com/docs/api
- group: agent
  href: https://artifacts.apis.io/autoura/mcp/autoura-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/autoura-mcp.yml
- group: build
  href: https://artifacts.apis.io/autoura/mcp/autoura-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/autoura-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/autoura/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/autoura/well-known/autoura-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/autoura-well-known.yml
- group: auth
  href: https://artifacts.apis.io/autoura/authentication/autoura-authentication.yml
  title: ''
  type: Authentication
  url: authentication/autoura-authentication.yml
- group: auth
  href: https://artifacts.apis.io/autoura/scopes/autoura-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/autoura-scopes.yml
- group: design
  href: https://artifacts.apis.io/autoura/conventions/autoura-conventions.yml
  title: ''
  type: Conventions
  url: conventions/autoura-conventions.yml
- group: design
  href: https://artifacts.apis.io/autoura/lifecycle/autoura-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/autoura-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/autoura/changelog/autoura-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/autoura-changelog.yml
- group: design
  href: https://artifacts.apis.io/autoura/conformance/autoura-conformance.yml
  title: ''
  type: Conformance
  url: conformance/autoura-conformance.yml
- group: design
  href: https://artifacts.apis.io/autoura/data-model/autoura-data-model.yml
  title: ''
  type: DataModel
  url: data-model/autoura-data-model.yml
- group: design
  href: https://artifacts.apis.io/autoura/asyncapi/autoura-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/autoura-webhooks.yml
- group: start
  href: https://artifacts.apis.io/autoura/sandbox/autoura-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/autoura-sandbox.yml
- group: design
  href: https://artifacts.apis.io/autoura/components/autoura-components.yml
  title: ''
  type: Components
  url: components/autoura-components.yml
- group: commercial
  href: https://artifacts.apis.io/autoura/plans/autoura-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/autoura-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/autoura/rate-limits/autoura-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/autoura-rate-limits.yml
- group: docs
  title: ''
  type: APIReference
  url: https://www.autoura.com/docs/api
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.autoura.com/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.autoura.com/docs/api/authentication
- group: commercial
  title: ''
  type: Pricing
  url: https://www.autoura.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.autoura.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.autoura.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.autoura.com/legal/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.autoura.com/contact
- group: commercial
  href: https://artifacts.apis.io/autoura/terms/autoura-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/autoura-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/autoura/privacy/autoura-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/autoura-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/autoura/eligibility/autoura-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/autoura-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/autoura/data-license/autoura-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/autoura-data-license.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.autoura.com/api/mcp
  - status: 401
    url: https://www.autoura.com/api/mcp
  - status: 200
    url: https://www.autoura.com
  reason: partner-login
  state: gated
created: '2025-03-01'
description: 'Autoura is a UK digital experience platform (DXP) for real-world tourism and travel experiences, operated by The Spontaneous Travel Company Limited. It structures and maintains experience data — venues, attractions, tours, routes, stops, accessibility and dietary signals, AI guide characters and storytelling — so travel companies, destination management organizations and, increasingly, AI agents can act on it. Autoura is agent-native rather than agent-adjacent: it advertises its own agent skill from a link rel="ai-skill" element in its homepage head, runs a hosted remote MCP server behind OAuth 2.1 with PKCE and dynamic client registration, exposes the same tool set as WebMCP on its PlanMyVisit consumer product, and addresses consumer profiles by DID with DIDComm v2 messaging. A REST API over api.autoura.com serves routes, stops, visits, characters, MoveMe audio and a consent-brokered consumer preference graph, with dietary requirements keyed on IATA airline special-meal codes.'
features:
- description: Access rich destination content including local attractions, points of interest, neighborhood guides, and cultural highlights for tourism applications and travel content platforms.
  name: Destination Content API
- description: Comprehensive cuisine data including local dishes, restaurant types, food tours, and gastronomic experience recommendations for culinary tourism applications.
  name: Cuisine and Food Guide API
- description: Pre-built tour itineraries and self-guided tour content for destinations, enabling travel apps to offer structured sightseeing experiences.
  name: Tour Itineraries
- description: Activity and experience data for destinations including outdoor activities, cultural experiences, adventure tourism, and seasonal events.
  name: Activity Recommendations
- description: Context-aware recommendation engine for suggesting local experiences based on traveler preferences, location, and time of visit.
  name: Personalized Recommendations
finops:
- has_sources: false
  method: generated
  name: Autoura Finops
  primary_unit: request
  service_category: API
  slug: autoura-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/autoura.png
integrations:
- description: Integration with travel booking platforms to surface Autoura activity and experience content alongside accommodation and transport bookings.
  name: Booking Platforms
- description: Combine Autoura POI and destination content with Google Maps, Mapbox, or Apple Maps for location-aware tourism applications.
  name: Mapping Services
- description: Embed Autoura destination content into CMS-based tourism websites using API integrations for dynamic content delivery.
  name: CMS Platforms
layout: provider
mcp_servers:
- description: Remote MCP server at api.autoura.com over HTTP requiring OAuth; 21 tools listed.
  name: Autoura MCP Server
  slug: autoura
modified: '2026-10-06'
name: Autoura
nav: Providers
network: true
overview: 'Autoura is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Tourism, Tours, Travel, Destination, and Experience.


  The Autoura catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Autoura''s developer surface includes engineering blog, documentation, authentication, changelog, sandbox, API reference, getting-started guide, and 31 more developer resources.'
plans:
- name: Autoura Plans Pricing
  plan_count: 3
  slug: autoura-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Autoura Rate Limits
  slug: autoura-rate-limits
scopes:
- name: Autoura Scopes
  scope_count: 3
  slug: autoura-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: thin
  composite: 33.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 15.1
      score: 20.6
      weight: 0.15
    base: 32.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.65
  coverage:
    artifact_dirs: 32
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 19.0
  previous_composite: 33.6
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/autoura/autoura-2026-06-20T172710.png
security:
- kind: authentication
  name: Autoura Authentication
  slug: autoura-authentication
  summary_line: apiKey/http/oauth2/openIdConnect · 6 schemes
- kind: domain-security
  name: Autoura Domain Security
  slug: autoura-domain-security
  summary_line: TLSv1.3 · HSTS
slug: autoura
tags:
- Tourism
- Tours
- Travel
- Destination
- Experience
- Digital Tourism
use_cases:
- description: Integrate Autoura destination content into travel booking apps and tourism portals to enhance destination discovery and trip planning.
  name: Travel App Integration
- description: Destination management organizations embed Autoura experience content into tourism websites to promote local attractions and activities.
  name: Destination Marketing
- description: Food and travel platforms use the Cuisine API to build gastronomic guides and food tour features for culinary travelers.
  name: Culinary Tourism
- description: Build digital tour guide applications with self-guided audio tours, interactive maps, and Autoura destination content.
  name: Digital Tour Guide Apps
website: https://www.autoura.com
---
