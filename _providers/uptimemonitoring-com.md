---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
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
    cli: false
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 48
  human_in_the_loop: 7
  name: Monitive Agentic Access
  operation_count: 100
  slug: uptimemonitoring-com-agentic-access
  summary_line: 100 operations · 48 acting · 7 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.uptimemonitoring.com
  baseurl_source: declared
  description: The Account API from Monitive — 16 operation(s) for account.
  name: Monitive Account API
  slug: uptimemonitoring-com-account-api
- baseURL: https://api.uptimemonitoring.com
  baseurl_source: declared
  description: The Admin API from Monitive — 7 operation(s) for admin.
  name: Monitive Admin API
  slug: uptimemonitoring-com-admin-api
- baseURL: https://api.uptimemonitoring.com
  baseurl_source: declared
  description: The Announcements API from Monitive — 2 operation(s) for announcements.
  name: Monitive Announcements API
  slug: uptimemonitoring-com-announcements-api
- baseURL: https://api.uptimemonitoring.com
  baseurl_source: declared
  description: The Email API from Monitive — 3 operation(s) for email.
  name: Monitive Email API
  slug: uptimemonitoring-com-email-api
- baseURL: https://api.uptimemonitoring.com
  baseurl_source: declared
  description: The Events API from Monitive — 4 operation(s) for events.
  name: Monitive Events API
  slug: uptimemonitoring-com-events-api
- baseURL: https://api.uptimemonitoring.com
  baseurl_source: declared
  description: The Feed API from Monitive — 2 operation(s) for feed.
  name: Monitive Feed API
  slug: uptimemonitoring-com-feed-api
- baseURL: https://api.uptimemonitoring.com
  baseurl_source: declared
  description: The Feed.xml API from Monitive — 1 operation(s) for feed.xml.
  name: Monitive Feed.xml API
  slug: uptimemonitoring-com-feed-xml-api
- baseURL: https://api.uptimemonitoring.com
  baseurl_source: declared
  description: The Incidents API from Monitive — 2 operation(s) for incidents.
  name: Monitive Incidents API
  slug: uptimemonitoring-com-incidents-api
- baseURL: https://api.uptimemonitoring.com
  baseurl_source: declared
  description: The Keys API from Monitive — 3 operation(s) for keys.
  name: Monitive Keys API
  slug: uptimemonitoring-com-keys-api
- baseURL: https://api.uptimemonitoring.com
  baseurl_source: declared
  description: The Monitors API from Monitive — 7 operation(s) for monitors.
  name: Monitive Monitors API
  slug: uptimemonitoring-com-monitors-api
- baseURL: https://api.uptimemonitoring.com
  baseurl_source: declared
  conformant_ops: 3
  description: The OAuth API from Monitive — 16 operation(s) for oauth.
  name: Monitive OAuth API
  slug: uptimemonitoring-com-oauth-api
- baseURL: https://api.uptimemonitoring.com
  baseurl_source: declared
  conformant_ops: 2
  description: The Public API from Monitive — 7 operation(s) for public.
  name: Monitive Public API
  slug: uptimemonitoring-com-public-api
- baseURL: https://api.uptimemonitoring.com
  baseurl_source: declared
  description: The Push API from Monitive — 4 operation(s) for push.
  name: Monitive Push API
  slug: uptimemonitoring-com-push-api
- baseURL: https://api.uptimemonitoring.com
  baseurl_source: declared
  description: The Recipients API from Monitive — 4 operation(s) for recipients.
  name: Monitive Recipients API
  slug: uptimemonitoring-com-recipients-api
- baseURL: https://api.uptimemonitoring.com
  baseurl_source: declared
  description: The Webhook Deliveries API from Monitive — 1 operation(s) for webhook deliveries.
  name: Monitive Webhook Deliveries API
  slug: uptimemonitoring-com-webhook-deliveries-api
artifact_total: 47
common:
- group: other
  href: https://artifacts.apis.io/uptimemonitoring-com/capabilities/uptimemonitoring-com-capability-edges.yml
  title: Monitive Business Capability Map
  type: CapabilityMap
  url: capabilities/uptimemonitoring-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/uptimemonitoring-com/agentic-access/uptimemonitoring-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/uptimemonitoring-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/uptimemonitoring-com/rate-limits/uptimemonitoring-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/uptimemonitoring-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/uptimemonitoring-com/plans/uptimemonitoring-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/uptimemonitoring-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/uptimemonitoring-com/rules/uptimemonitoring-com-rules.yml
  title: ''
  type: Spectral
  url: rules/uptimemonitoring-com-rules.yml
- group: design
  href: https://artifacts.apis.io/uptimemonitoring-com/json-ld/uptimemonitoring-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/uptimemonitoring-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/uptimemonitoring-com/vocabulary/uptimemonitoring-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/uptimemonitoring-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/uptimemonitoring-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/uptimemonitoring-com/data-model/uptimemonitoring-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/uptimemonitoring-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/uptimemonitoring-com/conventions/uptimemonitoring-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/uptimemonitoring-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/uptimemonitoring-com/conventions/uptimemonitoring-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/uptimemonitoring-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/uptimemonitoring-com/authentication/uptimemonitoring-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/uptimemonitoring-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/uptimemonitoring-com/errors/uptimemonitoring-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/uptimemonitoring-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/uptimemonitoring-com/conformance/uptimemonitoring-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/uptimemonitoring-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/uptimemonitoring-com/llms/uptimemonitoring-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/uptimemonitoring-com-llms.txt
- group: build
  href: https://artifacts.apis.io/uptimemonitoring-com/mcp/uptimemonitoring-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/uptimemonitoring-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/uptimemonitoring-com/mcp/uptimemonitoring-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/uptimemonitoring-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/uptimemonitoring-com/well-known/uptimemonitoring-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/uptimemonitoring-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/uptimemonitoring-com/hosts/uptimemonitoring-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/uptimemonitoring-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/uptimemonitoring-com/vendors/uptimemonitoring-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/uptimemonitoring-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/uptimemonitoring-com/security/uptimemonitoring-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uptimemonitoring-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://uptimemonitoring.com/
- group: docs
  title: ''
  type: Documentation
  url: https://uptimemonitoring.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://uptimemonitoring.com/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://uptimemonitoring.com/docs/
- group: company
  title: ''
  type: Blog
  url: https://uptimemonitoring.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/uptimemonitoring
- group: operate
  title: ''
  type: Roadmap
  url: https://uptimemonitoring.com/roadmap/
- group: commercial
  title: ''
  type: Pricing
  url: https://uptimemonitoring.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://uptimemonitoring.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://uptimemonitoring.com/
- group: commercial
  href: https://artifacts.apis.io/uptimemonitoring-com/terms/uptimemonitoring-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/uptimemonitoring-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/uptimemonitoring-com/eligibility/uptimemonitoring-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/uptimemonitoring-com-eligibility.yml
created: '2026-10-31'
description: Monitive offers UptimeMonitoring.com, an API‑first uptime monitoring platform for developers, CI/CD pipelines, and AI agents. It provides programmable health checks, alerting, status pages, and integrates with deployment workflows. The service includes a free tier with up to 50 monitors, flexible pricing, and detailed documentation for automated monitoring of websites and endpoints.
finops:
- has_sources: true
  method: derived
  name: Monitive Finops
  primary_unit: ''
  service_category: ''
  slug: uptimemonitoring-com-finops
  template: true
image: https://uptimemonitoring.com/og-default.png
json_schemas:
- name: Account
  property_count: 12
  slug: uptimemonitoring-com-account
- name: AdminPingResponse
  property_count: 3
  slug: uptimemonitoring-com-admin-ping-response
- name: AnnouncementInput
  property_count: 4
  slug: uptimemonitoring-com-announcement-input
- name: AnnouncementListResponse
  property_count: 1
  slug: uptimemonitoring-com-announcement-list-response
- name: Announcement
  property_count: 6
  slug: uptimemonitoring-com-announcement
- name: AnnouncementUpdate
  property_count: 4
  slug: uptimemonitoring-com-announcement-update
- name: APIKeyCreated
  property_count: 7
  slug: uptimemonitoring-com-apikey-created
- name: APIKey
  property_count: 8
  slug: uptimemonitoring-com-apikey
- name: FeedResponse
  property_count: 2
  slug: uptimemonitoring-com-feed-response
- name: Incident
  property_count: 12
  slug: uptimemonitoring-com-incident
- name: KillSwitchStatus
  property_count: 2
  slug: uptimemonitoring-com-kill-switch-status
- name: MonitorInput
  property_count: 12
  slug: uptimemonitoring-com-monitor-input
- name: MonitorRecipients
  property_count: 2
  slug: uptimemonitoring-com-monitor-recipients
- name: PushSubscriptionRequest
  property_count: 4
  slug: uptimemonitoring-com-push-subscription-request
- name: PushSubscriptionResponse
  property_count: 4
  slug: uptimemonitoring-com-push-subscription-response
- name: RecipientPatch
  property_count: 4
  slug: uptimemonitoring-com-recipient-patch
- name: Recipient
  property_count: 11
  slug: uptimemonitoring-com-recipient
- name: StatusPageJSON
  property_count: 13
  slug: uptimemonitoring-com-status-page-json
- name: TransitionDropsStatus
  property_count: 4
  slug: uptimemonitoring-com-transition-drops-status
- name: UptimeDay
  property_count: 4
  slug: uptimemonitoring-com-uptime-day
- name: WebhookDeliveryCursorListResponse
  property_count: 3
  slug: uptimemonitoring-com-webhook-delivery-cursor-list-response
- name: WebhookDeliveryListResponse
  property_count: 4
  slug: uptimemonitoring-com-webhook-delivery-list-response
jsonld:
- class_count: 50
  name: Uptimemonitoring Com Context
  property_count: 165
  slug: uptimemonitoring-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.uptimemonitoring.com.
  name: Monitive MCP Server
  slug: uptimemonitoring-com-mcp-yml
modified: '2026-10-31'
name: Monitive
nav: Providers
network: true
overview: 'Monitive publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Account API, Admin API, Announcements API, and 12 more. Tagged areas include Uptime Monitoring, API-First, Developer Tools, Observability, and Software-as-a-Service.


  The Monitive catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Monitive''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 27 more developer resources.'
plans:
- name: Monitive Plans Pricing
  plan_count: 1
  slug: uptimemonitoring-com-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 2
  name: Monitive Rate Limits
  slug: uptimemonitoring-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Monitive API Rules
  rule_count: 13
  severity_counts:
    error: 7
    hint: 0
    info: 2
    warn: 4
  slug: uptimemonitoring-com-rules
score:
  band: strong
  composite: 59.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 55.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.99
  coverage:
    artifact_dirs: 39
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 35.6
    contract_quality: 74.8
    developer_ergonomics: 48.1
    discoverability: 85.0
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
security:
- kind: authentication
  name: Monitive Authentication
  slug: uptimemonitoring-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Monitive Domain Security
  slug: uptimemonitoring-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: create-monitor
  slug: uptimemonitoring-com-create-monitor
  url: https://artifacts.apis.io/uptimemonitoring-com/skills/uptimemonitoring-com-create-monitor.md
slug: uptimemonitoring-com
tags:
- Uptime Monitoring
- API-First
- Developer Tools
- Observability
- Software-as-a-Service
website: https://uptimemonitoring.com/
---
