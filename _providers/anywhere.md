---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 55.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 1
  name: Anywhere Agentic Access
  operation_count: 32
  slug: anywhere-agentic-access
  summary_line: 32 operations · 15 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://anywhere.place/api/v1
  baseurl_source: declared
  description: The person's calendar events mirrored into Anywhere
  name: Anywhere Calendar API
  slug: anywhere-calendar-api
- baseURL: https://anywhere.place/api/v1
  baseurl_source: declared
  description: Conversations you belong to, their message history, and messages sent in them as the person
  name: Anywhere Chats API
  slug: anywhere-chats-api
- baseURL: https://anywhere.place/api/v1
  baseurl_source: declared
  description: The location, history and calendar sharing available from friends
  name: Anywhere Friends API
  slug: anywhere-friends-api
- baseURL: https://anywhere.place/api/v1
  baseurl_source: declared
  description: Every visit and trip the person made, in ranges and pages
  name: Anywhere History API
  slug: anywhere-history-api
- baseURL: https://anywhere.place/api/v1
  baseurl_source: declared
  description: Where the person is now
  name: Anywhere Location API
  slug: anywhere-location-api
- baseURL: https://anywhere.place/api/v1
  baseurl_source: declared
  description: Temporary lines on the map and notifications opening a map view on the person's phone
  name: Anywhere Map API
  slug: anywhere-map-api
- baseURL: https://anywhere.place/api/v1
  baseurl_source: declared
  description: Who the person is, and this connection's limits and usage
  name: Anywhere Person API
  slug: anywhere-person-api
- baseURL: https://anywhere.place/api/v1
  baseurl_source: declared
  description: 'The places on the person''s map: searched, read, saved, changed, taken off'
  name: Anywhere Places API
  slug: anywhere-places-api
- baseURL: https://anywhere.place/api/v1
  baseurl_source: declared
  description: 'The tags of the person''s places: the standard favorite and wantToGo, and their own'
  name: Anywhere Tags API
  slug: anywhere-tags-api
- baseURL: https://anywhere.place/api/v1
  baseurl_source: declared
  description: 'Callbacks on arrivals and departures: the person''s own, or a friend''s who shares their location, at a place or in a geofence'
  name: Anywhere Watches API
  slug: anywhere-watches-api
artifact_total: 31
common:
- group: agent
  href: https://artifacts.apis.io/anywhere/agentic-access/anywhere-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/anywhere-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/anywhere/rate-limits/anywhere-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/anywhere-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/anywhere/rules/anywhere-rules.yml
  title: ''
  type: Spectral
  url: rules/anywhere-rules.yml
- group: design
  href: https://artifacts.apis.io/anywhere/json-ld/anywhere-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/anywhere-context.jsonld
- group: design
  href: https://artifacts.apis.io/anywhere/vocabulary/anywhere-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/anywhere-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/anywhere/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/anywhere/data-model/anywhere-data-model.yml
  title: ''
  type: DataModel
  url: data-model/anywhere-data-model.yml
- group: operate
  href: https://artifacts.apis.io/anywhere/changelog/anywhere-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/anywhere-changelog.yml
- group: design
  href: https://artifacts.apis.io/anywhere/conventions/anywhere-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/anywhere-conventions.yml
- group: design
  href: https://artifacts.apis.io/anywhere/conventions/anywhere-conventions.yml
  title: ''
  type: Conventions
  url: conventions/anywhere-conventions.yml
- group: auth
  href: https://artifacts.apis.io/anywhere/scopes/anywhere-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/anywhere-scopes.yml
- group: operate
  href: https://artifacts.apis.io/anywhere/lifecycle/anywhere-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/anywhere-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/anywhere/lifecycle/anywhere-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/anywhere-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/anywhere/errors/anywhere-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/anywhere-error-codes.yml
- group: design
  href: https://artifacts.apis.io/anywhere/errors/anywhere-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/anywhere-problem-types.yml
- group: design
  href: https://artifacts.apis.io/anywhere/conformance/anywhere-conformance.yml
  title: ''
  type: Conformance
  url: conformance/anywhere-conformance.yml
- group: other
  href: https://artifacts.apis.io/anywhere/overlays/anywhere-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/anywhere-openapi-overlay.yaml
- group: build
  href: https://artifacts.apis.io/anywhere/mcp/anywhere-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/anywhere-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/anywhere/mcp/anywhere-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/anywhere-mcp.yml
- group: agent
  href: https://artifacts.apis.io/anywhere/well-known/anywhere-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/anywhere-well-known.yml
- group: other
  href: https://artifacts.apis.io/anywhere/hosts/anywhere-hosts.yml
  title: ''
  type: Hosts
  url: hosts/anywhere-hosts.yml
- group: build
  href: https://artifacts.apis.io/anywhere/integrations/anywhere-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/anywhere-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/anywhere/vendors/anywhere-vendors.yml
  title: ''
  type: Vendors
  url: vendors/anywhere-vendors.yml
- group: auth
  href: https://artifacts.apis.io/anywhere/authentication/anywhere-authentication.yml
  title: ''
  type: Authentication
  url: authentication/anywhere-authentication.yml
- group: auth
  href: https://artifacts.apis.io/anywhere/security/anywhere-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anywhere-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://anywhere.fenn.chat
- group: operate
  title: ''
  type: Support
  url: https://anywhere.place/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://anywhere.place/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://anywhere.place/privacy
- group: other
  title: ''
  type: MobileApp
  url: https://apps.apple.com/app/id6823839358
created: '2026-12-09'
description: Anywhere is a personal map app for iPhone from Fenn AI LLC (San Francisco, backed by Y Combinator) that puts your places, plans, friends and memories on one living map and connects them to your AI agent. Its built-in assistant is Fenn, and its terms of use cover the iPhone app, the website at anywhere.place and the Anywhere agent API, through which outside AI agents you connect can act on your map with your permission. An Android version is announced as coming soon.
examples:
- key_count: 3
  name: Anywhere Mcp Tools List
  slug: anywhere-mcp-tools-list
image: https://anywhere.place/assets/website-preview.png
json_schemas:
- name: Location
  property_count: 9
  slug: anywhere-location
- name: Me
  property_count: 5
  slug: anywhere-me
- name: MessagePage
  property_count: 2
  slug: anywhere-message-page
- name: MessageWriteResult
  property_count: 2
  slug: anywhere-message-write-result
- name: Place
  property_count: 23
  slug: anywhere-place
- name: RecommendationResult
  property_count: 2
  slug: anywhere-recommendation-result
jsonld:
- class_count: 36
  name: Anywhere Context
  property_count: 108
  slug: anywhere-context
layout: provider
mcp_servers:
- description: 'Anywhere''s own remote MCP server: a stateless Streamable HTTP server at https://anywhere.place/mcp answering in JSON. The provider documents that its tools are the agent API''s REST operations under th'
  name: Anywhere MCP server
  slug: anywhere
modified: '2026-12-09'
name: Anywhere
nav: Providers
network: true
overview: 'Anywhere publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Calendar API, Chats API, Friends API, and 7 more. Tagged areas include Company, Maps, Location Sharing, AI Agents, and Consumer App.


  The Anywhere catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Anywhere''s developer surface includes changelog, authentication, support, and 27 more developer resources.'
plans:
- name: Anywhere Plans Pricing
  plan_count: 0
  slug: anywhere-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 6
  name: Anywhere Rate Limits
  slug: anywhere-rate-limits
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: Anywhere API Rules
  rule_count: 71
  severity_counts:
    error: 62
    hint: 0
    info: 2
    warn: 7
  slug: anywhere-rules
scopes:
- name: Anywhere Scopes
  scope_count: 1
  slug: anywhere-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 51.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.18
      facet: regulatory
      mean: 15.1
      score: 29.6
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 45.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.15
  coverage:
    artifact_dirs: 28
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 35.6
    contract_quality: 77.3
    developer_ergonomics: 27.3
    discoverability: 68.3
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: Anywhere Authentication
  slug: anywhere-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Anywhere Domain Security
  slug: anywhere-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
skill_count: 5
skills:
- name: draw-and-show-a-route
  slug: anywhere-draw-and-show-a-route
  url: https://artifacts.apis.io/anywhere/skills/anywhere-draw-and-show-a-route.md
- name: message-in-a-conversation
  slug: anywhere-message-in-a-conversation
  url: https://artifacts.apis.io/anywhere/skills/anywhere-message-in-a-conversation.md
- name: review-history
  slug: anywhere-review-history
  url: https://artifacts.apis.io/anywhere/skills/anywhere-review-history.md
- name: save-and-tag-a-place
  slug: anywhere-save-and-tag-a-place
  url: https://artifacts.apis.io/anywhere/skills/anywhere-save-and-tag-a-place.md
- name: watch-for-arrivals
  slug: anywhere-watch-for-arrivals
  url: https://artifacts.apis.io/anywhere/skills/anywhere-watch-for-arrivals.md
slug: anywhere
tags:
- Company
- Maps
- Location Sharing
- AI Agents
- Consumer App
- Social
- Y Combinator
website: http://anywhere.fenn.chat
---
