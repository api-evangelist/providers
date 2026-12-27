---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 57.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 223
  human_in_the_loop: 15
  name: SolidPing Agentic Access
  operation_count: 417
  slug: solidping-io-agentic-access
  summary_line: 417 operations · 223 acting · 15 human-in-the-loop
api_count: 1
apis:
- baseURL: https://solidping.io
  baseurl_source: declared
  description: Routes a deported agent calls with its Ed25519 signed headers
  name: SolidPing Agents API
  slug: solidping-io-agents-api
- baseURL: https://solidping.io
  baseurl_source: declared
  description: Authentication and token management
  name: SolidPing Authentication API
  slug: solidping-io-authentication-api
- baseURL: https://solidping.io
  baseurl_source: declared
  description: Status badge generation
  name: SolidPing Badges API
  slug: solidping-io-badges-api
- baseURL: https://solidping.io
  baseurl_source: declared
  description: Notification channels / integrations and per-check bindings
  name: SolidPing Channels API
  slug: solidping-io-channels-api
- baseURL: https://solidping.io
  baseurl_source: declared
  description: Check group management
  name: SolidPing Check Groups API
  slug: solidping-io-check-groups-api
- baseURL: https://solidping.io
  baseurl_source: declared
  description: Check type catalog and sample configurations
  name: SolidPing Check Types API
  slug: solidping-io-check-types-api
- baseURL: https://solidping.io
  baseurl_source: declared
  description: Monitoring check management
  name: SolidPing Checks API
  slug: solidping-io-checks-api
- baseURL: https://solidping.io
  baseurl_source: declared
  description: Network discovery scans and suggested checks
  name: SolidPing Discovery API
  slug: solidping-io-discovery-api
- baseURL: https://solidping.io
  baseurl_source: declared
  description: Per-recipient email suppression (unsubscribe) list
  name: SolidPing Email Suppressions API
  slug: solidping-io-email-suppressions-api
- baseURL: https://solidping.io
  baseurl_source: declared
  description: Per-organization entitlement limits and audit log
  name: SolidPing Entitlements API
  slug: solidping-io-entitlements-api
- baseURL: https://solidping.io
  baseurl_source: declared
  description: Escalation policies with ordered steps and targets
  name: SolidPing Escalation Policies API
  slug: solidping-io-escalation-policies-api
- baseURL: https://solidping.io
  baseurl_source: declared
  description: Audit events and activity log
  name: SolidPing Events API
  slug: solidping-io-events-api
- baseURL: https://solidping.io
  baseurl_source: declared
  description: Org-scoped file storage metadata and content
  name: SolidPing Files API
  slug: solidping-io-files-api
- baseURL: https://solidping.io
  baseurl_source: declared
  description: Incident management and tracking
  name: SolidPing Incidents API
  slug: solidping-io-incidents-api
- baseURL: https://solidping.io
  baseurl_source: declared
  description: Organization invitations
  name: SolidPing Invitations API
  slug: solidping-io-invitations-api
- baseURL: https://solidping.io
  baseurl_source: declared
  description: Background job management
  name: SolidPing Jobs API
  slug: solidping-io-jobs-api
- baseURL: https://solidping.io
  baseurl_source: declared
  description: Context and notes written about the organization, check groups and checks, and the effective context agents read
  name: SolidPing Knowledge API
  slug: solidping-io-knowledge-api
- baseURL: https://solidping.io
  baseurl_source: declared
  description: Label key/value autocomplete
  name: SolidPing Labels API
  slug: solidping-io-labels-api
- baseURL: https://solidping.io
  baseurl_source: declared
  description: Scheduled maintenance windows and their check coverage
  name: SolidPing Maintenance Windows API
  slug: solidping-io-maintenance-windows-api
- baseURL: https://solidping.io
  baseurl_source: declared
  description: System management endpoints
  name: SolidPing Management API
  slug: solidping-io-management-api
- baseURL: https://solidping.io
  baseurl_source: declared
  description: Organization member management
  name: SolidPing Members API
  slug: solidping-io-members-api
- baseURL: https://solidping.io
  baseurl_source: declared
  description: Requests to join an organization (requester and admin sides)
  name: SolidPing Membership Requests API
  slug: solidping-io-membership-requests-api
- baseURL: https://solidping.io
  baseurl_source: declared
  description: Per-incident/user/org notification delivery audit and per-user notification routes and contacts
  name: SolidPing Notifications API
  slug: solidping-io-notifications-api
- baseURL: https://solidping.io
  baseurl_source: declared
  description: On-call schedules, overrides, rotation preview, and iCal feeds
  name: SolidPing On-Call Schedules API
  slug: solidping-io-on-call-schedules-api
- baseURL: https://solidping.io
  baseurl_source: declared
  description: Organization creation and settings
  name: SolidPing Organizations API
  slug: solidping-io-organizations-api
- baseURL: https://solidping.io
  baseurl_source: declared
  description: Org admin management of private locations and their deported agents
  name: SolidPing Private locations API
  slug: solidping-io-private-locations-api
- baseURL: https://solidping.io
  baseurl_source: declared
  description: Available monitoring regions
  name: SolidPing Regions API
  slug: solidping-io-regions-api
- baseURL: https://solidping.io
  baseurl_source: declared
  description: Check results and statistics
  name: SolidPing Results API
  slug: solidping-io-results-api
- baseURL: https://solidping.io
  baseurl_source: declared
  description: Severity primitives (channel-set bundles)
  name: SolidPing Severities API
  slug: solidping-io-severities-api
- baseURL: https://solidping.io
  baseurl_source: declared
  description: Service-level objectives, error budgets, and scheduled uptime reports
  name: SolidPing SLOs API
  slug: solidping-io-slos-api
- baseURL: https://solidping.io
  baseurl_source: declared
  description: Public status pages, their sections, resources, incidents and subscribers
  name: SolidPing Status Pages API
  slug: solidping-io-status-pages-api
- baseURL: https://solidping.io
  baseurl_source: declared
  description: Status page incident updates published to subscribers
  name: SolidPing Status Updates API
  slug: solidping-io-status-updates-api
- baseURL: https://solidping.io
  baseurl_source: declared
  description: 'Instance support inbox — inbound human messages captured from the bot channels, and replies back through them. Super admin only. Threads belong to the INSTANCE, not to an organization: the sender is f'
  name: SolidPing Support API
  slug: solidping-io-support-api
- baseURL: https://solidping.io
  baseurl_source: declared
  description: System-wide configuration (super admin only)
  name: SolidPing System API
  slug: solidping-io-system-api
- baseURL: https://solidping.io
  baseurl_source: declared
  description: Teams and their rights on check groups (admin)
  name: SolidPing Teams API
  slug: solidping-io-teams-api
- baseURL: https://solidping.io
  baseurl_source: declared
  description: Public, anonymous one-off checks (website down, SSL, DNS lookup, port checker)
  name: SolidPing Tools API
  slug: solidping-io-tools-api
artifact_total: 52
asyncapis:
- description: ''
  name: Solidping Io Webhooks
  slug: solidping-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/solidping-io/agentic-access/solidping-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/solidping-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/solidping-io/plans/solidping-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/solidping-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/solidping-io/rules/solidping-io-rules.yml
  title: ''
  type: Spectral
  url: rules/solidping-io-rules.yml
- group: design
  href: https://artifacts.apis.io/solidping-io/json-ld/solidping-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/solidping-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/solidping-io/vocabulary/solidping-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/solidping-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/solidping-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/solidping-io/asyncapi/solidping-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/solidping-io-webhooks.yml
- group: build
  href: https://artifacts.apis.io/solidping-io/cli/solidping-io-cli.yml
  title: ''
  type: CLI
  url: cli/solidping-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/solidping-io/changelog/solidping-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/solidping-io-changelog.yml
- group: auth
  href: https://artifacts.apis.io/solidping-io/authentication/solidping-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/solidping-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/solidping-io/errors/solidping-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/solidping-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/solidping-io/conformance/solidping-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/solidping-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/solidping-io/llms/solidping-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/solidping-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/solidping-io/well-known/solidping-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/solidping-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/solidping-io/hosts/solidping-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/solidping-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/solidping-io/vendors/solidping-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/solidping-io-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.solidping.io/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/solidping
- group: auth
  href: https://artifacts.apis.io/solidping-io/security/solidping-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/solidping-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://solidping.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.solidping.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.solidping.io/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.solidping.io/intro
- group: commercial
  title: ''
  type: Pricing
  url: https://www.solidping.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.solidping.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.solidping.io/saas/privacy
created: '2026-12-24'
description: SolidPing is a distributed monitoring platform designed for checking the availability and performance of services across multiple protocols. It offers self‑hosted uptime monitoring with a distributed worker network, supporting HTTP, TCP, ICMP, DNS and many other check types. Users can create checks via a web UI or API, receive instant incident alerts, and publish status pages for their services. The platform is open source under AGPL‑3.0 and can be deployed via Docker, Kubernetes, or binary installations, providing flexible, privacy‑focused monitoring for teams.
json_schemas:
- name: Check
  property_count: 53
  slug: solidping-io-check
- name: CreateCheckRequest
  property_count: 28
  slug: solidping-io-create-check-request
- name: CreateStatusPageRequest
  property_count: 23
  slug: solidping-io-create-status-page-request
- name: IncidentDetail
  property_count: 27
  slug: solidping-io-incident-detail
- name: StatusPage
  property_count: 46
  slug: solidping-io-status-page
- name: UpdateCheckRequest
  property_count: 29
  slug: solidping-io-update-check-request
jsonld:
- class_count: 120
  name: Solidping Io Context
  property_count: 338
  slug: solidping-io-context
layout: provider
modified: '2026-12-24'
name: SolidPing
nav: Providers
network: true
overview: 'SolidPing publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 36 APIs, including Agents API, Authentication API, Badges API, and 33 more. Tagged areas include Monitoring, Open Source, Uptime, and Distributed.


  The SolidPing catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  SolidPing''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, pricing, and 19 more developer resources.'
plans:
- name: SolidPing Plans Pricing
  plan_count: 5
  slug: solidping-io-plans-pricing
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: SolidPing API Rules
  rule_count: 65
  severity_counts:
    error: 44
    hint: 0
    info: 5
    warn: 16
  slug: solidping-io-rules
score:
  band: developing
  composite: 53.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 51.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.33
  coverage:
    artifact_dirs: 23
    catalog_earned: 67.8
    catalog_earned_first_party: 12.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 68.1
    developer_ergonomics: 50.6
    discoverability: 60.7
    operational_transparency: 26.2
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
      total: 36
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: SolidPing Authentication
  slug: solidping-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SolidPing Domain Security
  slug: solidping-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: solidping-io-add-member-with-contact
  slug: solidping-io-add-member-with-contact
  url: https://artifacts.apis.io/solidping-io/skills/solidping-io-add-member-with-contact.md
- name: solidping-io-create-and-test-channel
  slug: solidping-io-create-and-test-channel
  url: https://artifacts.apis.io/solidping-io/skills/solidping-io-create-and-test-channel.md
- name: solidping-io-export-events
  slug: solidping-io-export-events
  url: https://artifacts.apis.io/solidping-io/skills/solidping-io-export-events.md
slug: solidping-io
tags:
- Monitoring
- Open Source
- Uptime
- Distributed
website: https://solidping.io/
---
