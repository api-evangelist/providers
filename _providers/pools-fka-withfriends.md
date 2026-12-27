---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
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
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.1
  scored_at: '2026-12-26'
api_count: 5
apis:
- baseURL: https://pools.events/api/public-events/v1/
  baseurl_source: declared
  description: Search public Pools event listings and read event details without a key; GET with action=search_events, action=get_event, or action=tools to discover filters and limits.
  name: Pools Public Events API
  slug: pools-public-events-api
- description: 'Manage your own Pools account with a personal bearer key: tickets, RSVPs, contributions, memberships, follows, calendars, and delegated operations across the organizations and community pools you belo'
  name: Pools Account API
  slug: pools-account-api
- baseURL: https://pools.events/api/organization-events/v1/
  baseurl_source: declared
  description: Create, preview, edit, duplicate and delete events, manage ticket tiers, guest lists and check-in, and pull reports for one organization using an organization key.
  name: Pools Organization Events API
  slug: pools-organization-events-api
- description: 'Manage one community pool (a curated shared event calendar): event submissions, sources, team, splash page design and newsletters, using a community pool key.'
  name: Pools Community Pools API
  slug: pools-community-pools-api
- description: Remote Streamable HTTP MCP server. Public event search and details work without sign-in; account and organizer tools require OAuth sign-in with a registered client or a bearer key. A public-only serve
  name: Pools MCP Server
  slug: pools-mcp-server
artifact_total: 16
common:
- group: operate
  href: https://artifacts.apis.io/pools-fka-withfriends/rate-limits/pools-fka-withfriends-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pools-fka-withfriends-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pools-fka-withfriends/plans/pools-fka-withfriends-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pools-fka-withfriends-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pools-fka-withfriends/rules/pools-fka-withfriends-rules.yml
  title: ''
  type: Spectral
  url: rules/pools-fka-withfriends-rules.yml
- group: design
  href: https://artifacts.apis.io/pools-fka-withfriends/json-ld/pools-fka-withfriends-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pools-fka-withfriends-context.jsonld
- group: design
  href: https://artifacts.apis.io/pools-fka-withfriends/vocabulary/pools-fka-withfriends-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pools-fka-withfriends-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pools-fka-withfriends/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pools-fka-withfriends/data-model/pools-fka-withfriends-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pools-fka-withfriends-data-model.yml
- group: design
  href: https://artifacts.apis.io/pools-fka-withfriends/conventions/pools-fka-withfriends-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/pools-fka-withfriends-conventions.yml
- group: design
  href: https://artifacts.apis.io/pools-fka-withfriends/conventions/pools-fka-withfriends-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pools-fka-withfriends-conventions.yml
- group: auth
  href: https://artifacts.apis.io/pools-fka-withfriends/authentication/pools-fka-withfriends-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pools-fka-withfriends-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pools-fka-withfriends/scopes/pools-fka-withfriends-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/pools-fka-withfriends-scopes.yml
- group: design
  href: https://artifacts.apis.io/pools-fka-withfriends/errors/pools-fka-withfriends-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pools-fka-withfriends-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pools-fka-withfriends/conformance/pools-fka-withfriends-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pools-fka-withfriends-conformance.yml
- group: build
  href: https://artifacts.apis.io/pools-fka-withfriends/mcp/pools-fka-withfriends-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/pools-fka-withfriends-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/pools-fka-withfriends/mcp/pools-fka-withfriends-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pools-fka-withfriends-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pools-fka-withfriends/well-known/pools-fka-withfriends-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pools-fka-withfriends-well-known.yml
- group: other
  href: https://artifacts.apis.io/pools-fka-withfriends/hosts/pools-fka-withfriends-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pools-fka-withfriends-hosts.yml
- group: build
  href: https://artifacts.apis.io/pools-fka-withfriends/integrations/pools-fka-withfriends-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pools-fka-withfriends-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pools-fka-withfriends/vendors/pools-fka-withfriends-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pools-fka-withfriends-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://pools.events/
- group: docs
  title: ''
  type: Documentation
  url: https://pools.events/features/event-api/
- group: docs
  title: ''
  type: APIReference
  url: https://pools.events/features/event-api/
- group: start
  title: ''
  type: GettingStarted
  url: https://pools.events/ai/
- group: other
  title: ''
  type: Features
  url: https://pools.events/features/
- group: build
  title: ''
  type: Integrations
  url: https://pools.events/features/integrations/
- group: commercial
  title: ''
  type: Pricing
  url: https://pools.events/features/
- group: company
  title: ''
  type: About
  url: https://pools.events/about/
- group: start
  title: ''
  type: Login
  url: https://pools.events/accounts/login/
- group: start
  title: ''
  type: SignUp
  url: https://pools.events/host/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pools.events/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pools.events/privacy/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/pools.events/
- group: auth
  href: https://artifacts.apis.io/pools-fka-withfriends/security/pools-fka-withfriends-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pools-fka-withfriends-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://pools.events/privacy/
created: '2026-12-23'
description: Pools (formerly Withfriends, operated by Better Network, Inc.) is an event ticketing, membership and community platform for DIY art, music and activist spaces. Organizers publish events, sell tickets and memberships, collect contributions, run the door and curate community pools (shared event calendars). Pools publishes an action-based HTTP API and a remote Model Context Protocol server with public event search that needs no key, plus account, organization and community-pool endpoints authenticated with bearer keys or OAuth.
image: https://friendstatic.s3.amazonaws.com/static/withfriends/images/brand/pools_banner.png
json_schemas:
- name: GetApiOrganizationEventsV1Response
  property_count: 2
  slug: pools-fka-withfriends-get-api-organization-events-v1-response
- name: GetApiPublicEventsV1Response
  property_count: 2
  slug: pools-fka-withfriends-get-api-public-events-v1-response
jsonld:
- class_count: 6
  name: Pools Fka Withfriends Context
  property_count: 16
  slug: pools-fka-withfriends-context
layout: provider
mcp_servers:
- description: Remote MCP server at pools.events over streamable HTTP requiring OAuth; 15 tools listed.
  name: Pools MCP Server
  slug: pools
modified: '2026-12-23'
name: Pools
nav: Providers
network: true
overview: 'Pools is listed with 5 APIs on the [APIs.io](https://apis.io/) network, including Public Events API, Organization Events API, and 3 more. Tagged areas include Company, Event, Ticketing, Membership, and Community.


  The Pools catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Pools'' developer surface includes authentication, documentation, API reference, getting-started guide, pricing, signup flow, and 28 more developer resources.'
plans:
- name: Pools Plans Pricing
  plan_count: 4
  slug: pools-fka-withfriends-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 8
  name: Pools Rate Limits
  slug: pools-fka-withfriends-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Pools API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: pools-fka-withfriends-rules
scopes:
- name: Pools Scopes
  scope_count: 38
  slug: pools-fka-withfriends-scopes
  summary_line: 38 scopes
score:
  band: developing
  composite: 45.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.49
      facet: regulatory
      mean: 15.1
      score: 31.7
      weight: 0.15
    base: 43.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.49
  coverage:
    artifact_dirs: 22
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 28.3
    developer_ergonomics: 41.3
    discoverability: 73.3
    operational_transparency: 28.6
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Pools Authentication
  slug: pools-fka-withfriends-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Pools Domain Security
  slug: pools-fka-withfriends-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: find-public-events
  slug: pools-fka-withfriends-find-public-events
  url: https://artifacts.apis.io/pools-fka-withfriends/skills/pools-fka-withfriends-find-public-events.md
slug: pools-fka-withfriends
tags:
- Company
- Event
- Ticketing
- Membership
- Community
- MCP
- Non-Profit
- Arts
website: https://pools.events/
---
