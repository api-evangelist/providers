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
  band: agent-ready
  band_gated_from: agent-native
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Nowadays Agentic Access
  operation_count: 5
  slug: nowadays-agentic-access
  summary_line: 5 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.nowadays.ai
  baseurl_source: declared
  description: The Admin API from Nowadays, for admin.
  name: Nowadays Admin API
  slug: nowadays-admin-api
- baseURL: https://api.nowadays.ai
  baseurl_source: declared
  description: The Events API from Nowadays, for events.
  name: Nowadays Events API
  slug: nowadays-events-api
artifact_total: 23
common:
- group: agent
  href: https://artifacts.apis.io/nowadays/agentic-access/nowadays-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nowadays-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/nowadays/rate-limits/nowadays-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nowadays-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nowadays/plans/nowadays-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nowadays-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nowadays/rules/nowadays-rules.yml
  title: ''
  type: Spectral
  url: rules/nowadays-rules.yml
- group: design
  href: https://artifacts.apis.io/nowadays/json-ld/nowadays-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nowadays-context.jsonld
- group: design
  href: https://artifacts.apis.io/nowadays/vocabulary/nowadays-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nowadays-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nowadays/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nowadays/data-model/nowadays-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nowadays-data-model.yml
- group: operate
  href: https://artifacts.apis.io/nowadays/changelog/nowadays-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nowadays-changelog.yml
- group: design
  href: https://artifacts.apis.io/nowadays/conventions/nowadays-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nowadays-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.nowadays.ai/security
- group: auth
  href: https://artifacts.apis.io/nowadays/authentication/nowadays-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nowadays-authentication.yml
- group: auth
  href: https://artifacts.apis.io/nowadays/scopes/nowadays-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/nowadays-scopes.yml
- group: operate
  href: https://artifacts.apis.io/nowadays/lifecycle/nowadays-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/nowadays-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nowadays/lifecycle/nowadays-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nowadays-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nowadays/errors/nowadays-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nowadays-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nowadays/conformance/nowadays-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nowadays-conformance.yml
- group: other
  href: https://artifacts.apis.io/nowadays/overlays/nowadays-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nowadays-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/nowadays/llms/nowadays-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nowadays-llms.txt
- group: other
  href: https://artifacts.apis.io/nowadays/a2a/nowadays-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/nowadays-a2a.yml
- group: build
  href: https://artifacts.apis.io/nowadays/mcp/nowadays-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/nowadays-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/nowadays/mcp/nowadays-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nowadays-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nowadays/well-known/nowadays-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nowadays-well-known.yml
- group: other
  href: https://artifacts.apis.io/nowadays/hosts/nowadays-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nowadays-hosts.yml
- group: build
  href: https://artifacts.apis.io/nowadays/integrations/nowadays-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/nowadays-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/nowadays/vendors/nowadays-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/nowadays-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.nowadays.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nowadays.ai/api/overview
- group: docs
  title: ''
  type: APIReference
  url: https://docs.nowadays.ai/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.nowadays.ai/api/quickstart
- group: company
  title: ''
  type: Blog
  url: https://www.nowadays.ai/blogs
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.nowadays.ai/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.nowadays.ai/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.nowadays.ai/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nowadays.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nowadays.ai/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://www.nowadays.ai/security
- group: operate
  title: ''
  type: StatusPage
  url: https://status.nowadays.ai/
- group: other
  title: ''
  type: Leadership
  url: https://www.nowadays.ai/team
- group: company
  title: ''
  type: Newsroom
  url: https://www.nowadays.ai/press
- group: auth
  href: https://artifacts.apis.io/nowadays/security/nowadays-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/nowadays-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/nowadays/security/nowadays-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nowadays-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nowadays/security/nowadays-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nowadays-domain-security.yml
created: '2026-12-23'
description: Nowadays is an AI-native event planning platform for corporate teams that handles the full event lifecycle — from venue sourcing and vendor outreach to proposal comparison, contract negotiation, and day-of coordination. Built by MIT engineers, it combines a vetted-venue database with AI email outreach, AI phone calls, and proposal-translation tools, and exposes a REST API plus a Model Context Protocol server so external agents and in-house systems can read and manage their organization's events programmatically.
image: https://www.nowadays.ai/opengraph-image.png
json_schemas:
- name: PaginatedPublicEventsDto
  property_count: 4
  slug: nowadays-paginated-public-events-dto
- name: PublicAuditEventPageDto
  property_count: 3
  slug: nowadays-public-audit-event-page-dto
- name: PublicCreateEventDto
  property_count: 2
  slug: nowadays-public-create-event-dto
- name: PublicEventDetailDto
  property_count: 12
  slug: nowadays-public-event-detail-dto
- name: PublicEventDetailsViewDto
  property_count: 23
  slug: nowadays-public-event-details-view-dto
- name: UpdateEventDetailsDto
  property_count: 29
  slug: nowadays-update-event-details-dto
jsonld:
- class_count: 14
  name: Nowadays Context
  property_count: 80
  slug: nowadays-context
layout: provider
mcp_servers:
- description: 'Remote Model Context Protocol server exposing Nowadays event-planning surfaces: events, venue sourcing, proposals, contracts, forms, landing pages and organization settings. Authentication is OAuth 2.'
  name: Nowadays MCP Server
  slug: nowadays-mcp-server
modified: '2026-12-25'
name: Nowadays
nav: Providers
network: true
overview: 'Nowadays publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Admin API and Events API. Tagged areas include Artificial Intelligence, Event Planning, Corporate Events, Venue Sourcing, and Hospitality.


  The Nowadays catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Nowadays'' developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 36 more developer resources.'
plans:
- name: Nowadays Plans Pricing
  plan_count: 3
  slug: nowadays-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 14
  name: Nowadays Rate Limits
  slug: nowadays-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Nowadays API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: nowadays-rules
scopes:
- name: Nowadays Scopes
  scope_count: 2
  slug: nowadays-scopes
  summary_line: 2 scopes
score:
  band: exemplar
  composite: 66.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.15
      facet: regulatory
      mean: 15.1
      score: 42.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.74
  coverage:
    artifact_dirs: 30
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 63.8
    contract_governance: 35.6
    contract_quality: 76.7
    developer_ergonomics: 48.3
    discoverability: 78.3
    operational_transparency: 73.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 42.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Nowadays Authentication
  slug: nowadays-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Nowadays Domain Security
  slug: nowadays-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Nowadays Vulnerability Disclosure
  slug: nowadays-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Nowadays Trust Center
  slug: nowadays-trust-center
  summary_line: GDPR
skill_count: 4
skills:
- name: nowadays-audit-ingest
  slug: nowadays-audit-ingest
  url: https://artifacts.apis.io/nowadays/skills/nowadays-audit-ingest.md
- name: nowadays-create-event
  slug: nowadays-create-event
  url: https://artifacts.apis.io/nowadays/skills/nowadays-create-event.md
- name: nowadays-read-events
  slug: nowadays-read-events
  url: https://artifacts.apis.io/nowadays/skills/nowadays-read-events.md
- name: nowadays-update-event
  slug: nowadays-update-event
  url: https://artifacts.apis.io/nowadays/skills/nowadays-update-event.md
slug: nowadays
tags:
- Artificial Intelligence
- Event Planning
- Corporate Events
- Venue Sourcing
- Hospitality
- RFP
- Event
- Meetings
- MCP
website: https://www.nowadays.ai/
---
