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
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 54.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 29
  human_in_the_loop: 0
  name: Envoy Agentic Access
  operation_count: 59
  slug: envoy-com-agentic-access
  summary_line: 59 operations · 29 acting
api_count: 8
apis:
- baseURL: https://api.envoy.com
  baseurl_source: declared
  description: The Blocklists API from Envoy, for blocklists.
  name: Envoy Blocklists API
  slug: envoy-com-blocklists-api
- baseURL: https://api.envoy.com
  baseurl_source: declared
  description: The Companies API from Envoy, for companies.
  name: Envoy Companies API
  slug: envoy-com-companies-api
- baseURL: https://api.envoy.com
  baseurl_source: declared
  description: The Deliveries API from Envoy, for deliveries.
  name: Envoy Deliveries API
  slug: envoy-com-deliveries-api
- baseURL: https://api.envoy.com
  baseurl_source: declared
  description: The Desks API from Envoy, for desks.
  name: Envoy Desks API
  slug: envoy-com-desks-api
- baseURL: https://app.envoy.com
  baseurl_source: declared
  description: The Devices API from Envoy, for devices.
  name: Envoy Devices API
  slug: envoy-com-devices-api
- baseURL: https://app.envoy.com
  baseurl_source: declared
  description: The Employees API from Envoy, for employees.
  name: Envoy Employees API
  slug: envoy-com-employees-api
- baseURL: https://app.envoy.com
  baseurl_source: declared
  description: The Entries API from Envoy, for entries.
  name: Envoy Entries API
  slug: envoy-com-entries-api
- baseURL: https://app.envoy.com
  baseurl_source: declared
  description: The Flows API from Envoy, for flows.
  name: Envoy Flows API
  slug: envoy-com-flows-api
- baseURL: https://app.envoy.com
  baseurl_source: declared
  description: The Invites API from Envoy, for invites.
  name: Envoy Invites API
  slug: envoy-com-invites-api
- baseURL: https://api.envoy.com
  baseurl_source: declared
  description: The Locations API from Envoy, for locations.
  name: Envoy Locations API
  slug: envoy-com-locations-api
- baseURL: https://api.envoy.com
  baseurl_source: declared
  description: The RecurringInvites API from Envoy, for recurringinvites.
  name: Envoy Recurring Invites API
  slug: envoy-com-recurringinvites-api
- baseURL: https://api.envoy.com
  baseurl_source: declared
  description: The Reservations API from Envoy, for reservations.
  name: Envoy Reservations API
  slug: envoy-com-reservations-api
- baseURL: https://api.envoy.com
  baseurl_source: declared
  description: The Spaces API from Envoy, for spaces.
  name: Envoy Spaces API
  slug: envoy-com-spaces-api
- baseURL: https://api.envoy.com
  baseurl_source: declared
  description: The Work Schedules API from Envoy, for work schedules.
  name: Envoy Work Schedules API
  slug: envoy-com-work-schedules-api
artifact_total: 49
common:
- group: agent
  href: https://artifacts.apis.io/envoy-com/agentic-access/envoy-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/envoy-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/envoy-com/rate-limits/envoy-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/envoy-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/envoy-com/plans/envoy-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/envoy-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/envoy-com/rules/envoy-com-rules.yml
  title: ''
  type: Spectral
  url: rules/envoy-com-rules.yml
- group: design
  href: https://artifacts.apis.io/envoy-com/json-ld/envoy-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/envoy-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/envoy-com/vocabulary/envoy-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/envoy-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/envoy-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/envoy-com/data-model/envoy-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/envoy-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/envoy-com/changelog/envoy-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/envoy-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/envoy-com/conventions/envoy-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/envoy-com-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.envoy.com/
- group: operate
  href: https://artifacts.apis.io/envoy-com/lifecycle/envoy-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/envoy-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/envoy-com/lifecycle/envoy-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/envoy-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/envoy-com/errors/envoy-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/envoy-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/envoy-com/conformance/envoy-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/envoy-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/envoy-com/overlays/envoy-com-core-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/envoy-com-core-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/envoy-com/llms/envoy-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/envoy-com-llms.txt
- group: build
  href: https://artifacts.apis.io/envoy-com/mcp/envoy-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/envoy-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/envoy-com/mcp/envoy-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/envoy-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/envoy-com/well-known/envoy-com-envoy-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/envoy-com-envoy-security.txt
- group: auth
  href: https://artifacts.apis.io/envoy-com/well-known/envoy-com-academy-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/envoy-com-academy-security.txt
- group: agent
  href: https://artifacts.apis.io/envoy-com/well-known/envoy-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/envoy-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/envoy-com/hosts/envoy-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/envoy-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/envoy-com/integrations/envoy-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/envoy-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/envoy-com/vendors/envoy-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/envoy-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/envoy-com/packages/envoy-com-packages.yml
  title: ''
  type: SDKs
  url: packages/envoy-com-packages.yml
- group: build
  href: https://artifacts.apis.io/envoy-com/packages/envoy-com-packages.yml
  title: ''
  type: Packages
  url: packages/envoy-com-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.envoy.com/hub/docs/create-a-setup-step
- group: auth
  href: https://artifacts.apis.io/envoy-com/scopes/envoy-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/envoy-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/envoy-com/authentication/envoy-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/envoy-com-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://envoy.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://envoy.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://developers.envoy.com/hub/docs
- group: docs
  title: ''
  type: APIReference
  url: https://developers.envoy.com/hub/reference/overview-1
- group: operate
  title: ''
  type: ChangeLog
  url: https://changelog.envoy.com/?categories=developers
- group: company
  title: ''
  type: Blog
  url: https://envoy.com/blog
- group: company
  title: ''
  type: Newsroom
  url: https://envoy.com/press
- group: commercial
  title: ''
  type: Pricing
  url: https://envoy.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://signup.envoy.com/
- group: start
  title: ''
  type: Login
  url: https://dashboard.envoy.com/login
- group: operate
  title: ''
  type: StatusPage
  url: https://status.envoy.com/
- group: operate
  title: ''
  type: Support
  url: https://envoy.help/en/
- group: operate
  title: ''
  type: Contact
  url: https://envoy.com/contact
- group: design
  title: ''
  type: Webhooks
  url: https://envoy.com/integrations/webhooks
- group: auth
  title: ''
  type: Security
  url: https://envoy.com/features/security
- group: learn
  title: ''
  type: Training
  url: https://academy.envoy.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/envoy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/3554116/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://envoy.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://envoy.com/legal/privacy-policy
- group: auth
  href: https://artifacts.apis.io/envoy-com/security/envoy-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/envoy-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/envoy-com/security/envoy-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/envoy-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/envoy-com/security/envoy-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/envoy-com-domain-security.yml
created: '2026-12-15'
description: Envoy is a workplace platform offering visitor management, workplace management (desks, rooms, deliveries) and emergency management to help companies run better and safer workplaces. Its developer platform at developers.envoy.com provides REST API guides and references, webhooks, an integrations SDK for building Envoy plugins, a developer changelog, and an Envoy MCP server at mcp.envoy.com. Envoy is backed by Initialized Capital and Menlo Ventures.
image: https://cdn.prod.website-files.com/64820bb890b5d776bb0c9faf/69a76baab2be6dd5facd7c60_Homepage_OG_Envoy-270303.jpg
json_schemas:
- name: Company
  property_count: 6
  slug: envoy-com-company
- name: CreateBlocklistInput
  property_count: 12
  slug: envoy-com-create-blocklist-input
- name: CreateDeskInput
  property_count: 8
  slug: envoy-com-create-desk-input
- name: CreateInviteInput
  property_count: 11
  slug: envoy-com-create-invite-input
- name: CreateRecurringInviteInput
  property_count: 8
  slug: envoy-com-create-recurring-invite-input
- name: CreateReservationInput
  property_count: 6
  slug: envoy-com-create-reservation-input
- name: Desk
  property_count: 13
  slug: envoy-com-desk
- name: https://app.envoy.com/a/visitors/api/v2/entriesrequest
  property_count: 1
  slug: envoy-com-entries-request
- name: Entry
  property_count: 19
  slug: envoy-com-entry
- name: FlowsByLocation
  property_count: 3
  slug: envoy-com-flows-by-location
- name: https://app.envoy.com/api/v2/invites/{{invite_id}}
  property_count: 3
  slug: envoy-com-invite
- name: https://app.envoy.com/a/visitors/api/v3/invitesrequest
  property_count: 1
  slug: envoy-com-invites-request
- name: https://app.envoy.com/api/v2/invites
  property_count: 3
  slug: envoy-com-invites
- name: Location
  property_count: 11
  slug: envoy-com-location
- name: Reservation
  property_count: 8
  slug: envoy-com-reservation
- name: Space
  property_count: 12
  slug: envoy-com-space
- name: UpdateBlocklistInput
  property_count: 12
  slug: envoy-com-update-blocklist-input
- name: UpdateDeskInput
  property_count: 4
  slug: envoy-com-update-desk-input
- name: UpdateRecurringInviteInput
  property_count: 8
  slug: envoy-com-update-recurring-invite-input
jsonld:
- class_count: 86
  name: Envoy Com Context
  property_count: 186
  slug: envoy-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.envoy.com over streamable HTTP requiring OAuth; 27 tools listed.
  name: Envoy MCP
  slug: envoy-mcp
modified: '2026-12-15'
name: Envoy
nav: Providers
network: true
overview: 'Envoy publishes 8 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Blocklists API, Companies API, Deliveries API, and 11 more. Tagged areas include Company, Visitor Management, Workplace Management, Facilities, and Security.


  The Envoy catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Envoy''s developer surface includes changelog, getting-started guide, authentication, documentation, API reference, engineering blog, pricing, and 46 more developer resources.'
plans:
- name: Envoy Plans Pricing
  plan_count: 8
  slug: envoy-com-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 1
  name: Envoy Rate Limits
  slug: envoy-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Envoy API Rules
  rule_count: 50
  severity_counts:
    error: 36
    hint: 0
    info: 4
    warn: 10
  slug: envoy-com-rules
scopes:
- name: Envoy Scopes
  scope_count: 34
  slug: envoy-com-scopes
  summary_line: 34 scopes · authorizationCode/password
score:
  band: exemplar
  composite: 70.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.75
      facet: regulatory
      mean: 15.1
      score: 46.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 66.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.57
  coverage:
    artifact_dirs: 29
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 8.7
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 61.5
    developer_ergonomics: 64.5
    discoverability: 91.7
    operational_transparency: 76.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 46.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Envoy Authentication
  slug: envoy-com-authentication
  summary_line: apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: Envoy Domain Security
  slug: envoy-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Envoy Vulnerability Disclosure
  slug: envoy-com-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Envoy Trust Center
  slug: envoy-com-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
skill_count: 5
skills:
- name: book-a-desk
  slug: envoy-com-book-a-desk
  url: https://artifacts.apis.io/envoy-com/skills/envoy-com-book-a-desk.md
- name: invite-a-visitor
  slug: envoy-com-invite-a-visitor
  url: https://artifacts.apis.io/envoy-com/skills/envoy-com-invite-a-visitor.md
- name: log-a-delivery
  slug: envoy-com-log-a-delivery
  url: https://artifacts.apis.io/envoy-com/skills/envoy-com-log-a-delivery.md
- name: schedule-an-employee-office-day
  slug: envoy-com-schedule-an-employee-office-day
  url: https://artifacts.apis.io/envoy-com/skills/envoy-com-schedule-an-employee-office-day.md
- name: sign-visitors-in-and-out
  slug: envoy-com-sign-visitors-in-and-out
  url: https://artifacts.apis.io/envoy-com/skills/envoy-com-sign-visitors-in-and-out.md
slug: envoy-com
tags:
- Company
- Visitor Management
- Workplace Management
- Facilities
- Security
- Webhook
- Integration
website: https://envoy.com/
---
