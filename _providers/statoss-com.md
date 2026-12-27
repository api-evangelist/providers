---
access_model:
  confidence: medium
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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 66
  human_in_the_loop: 2
  name: StatOSS Agentic Access
  operation_count: 113
  slug: statoss-com-agentic-access
  summary_line: 113 operations · 66 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://statoss.com/api/v1
  baseurl_source: declared
  description: An unclaimed agent's draft, with its sag_ token (see /auth.md). Nothing in it is public, checked or mailed until a person claims the agent.
  name: StatOSS Agents API
  slug: statoss-com-agents-api
- baseURL: https://statoss.com/api/v1
  baseurl_source: declared
  description: 'Where the account''s alerts can go: email addresses, chat channels, pagers and webhooks. Pages pick from the list.'
  name: StatOSS Alert destinations API
  slug: statoss-com-alert-destinations-api
- baseURL: https://statoss.com/api/v1
  baseurl_source: declared
  description: 'When an app''s issues alert: new, regressed, escalating, or so many events in so many minutes. On-call alerts.'
  name: StatOSS Alert rules API
  slug: statoss-com-alert-rules-api
- baseURL: https://statoss.com/api/v1
  baseurl_source: declared
  description: When a page's alerts go out and to whom, and a test alert.
  name: StatOSS Alert settings API
  slug: statoss-com-alert-settings-api
- baseURL: https://statoss.com/api/v1
  baseurl_source: declared
  description: The account's API keys. A key makes keys no broader than itself, and one made through a connected app is deleted when the app is disconnected or its access revoked. For the owner and admins.
  name: StatOSS API keys API
  slug: statoss-com-api-keys-api
- baseURL: https://statoss.com/api/v1
  baseurl_source: declared
  description: Apps that send errors, and each app's own levels, categories, fields and the rules that sort events into them.
  name: StatOSS Apps API
  slug: statoss-com-apps-api
- baseURL: https://statoss.com/api/v1
  baseurl_source: declared
  description: The team's own dashboards of widgets, read with their numbers, changed by plan then apply.
  name: StatOSS Dashboards API
  slug: statoss-com-dashboards-api
- baseURL: https://statoss.com/api/v1
  baseurl_source: declared
  description: Markers on the response-time chart.
  name: StatOSS Deploys API
  slug: statoss-com-deploys-api
- baseURL: https://statoss.com/api/v1
  baseurl_source: declared
  description: Events as Explore finds them, and one whole.
  name: StatOSS Events API
  slug: statoss-com-events-api
- baseURL: https://statoss.com/api/v1
  baseurl_source: declared
  description: Incidents and maintenance windows, with updates.
  name: StatOSS Incidents API
  slug: statoss-com-incidents-api
- baseURL: https://statoss.com/api/v1
  baseurl_source: declared
  description: The events of an app grouped into issues, as the dashboard's Issues lists them, and the changes people make to them.
  name: StatOSS Issues API
  slug: statoss-com-issues-api
- baseURL: https://statoss.com/api/v1
  baseurl_source: declared
  description: What the key in use can do.
  name: StatOSS Keys API
  slug: statoss-com-keys-api
- baseURL: https://statoss.com/api/v1
  baseurl_source: declared
  description: 'An app''s log alert rules: a search and a condition over a window that opens an on-call alert.'
  name: StatOSS Log alerts API
  slug: statoss-com-log-alerts-api
- baseURL: https://statoss.com/api/v1
  baseurl_source: declared
  description: 'Log lines of the key''s apps: search, live tail, one line with the lines around it, volume, facets and patterns.'
  name: StatOSS Logs API
  slug: statoss-com-logs-api
- baseURL: https://statoss.com/api/v1
  baseurl_source: declared
  description: What a page checks.
  name: StatOSS Monitors API
  slug: statoss-com-monitors-api
- baseURL: https://statoss.com/api/v1
  baseurl_source: declared
  description: Who is on call now, by schedule and by escalation policy level, and a page's alerts.
  name: StatOSS On call API
  slug: statoss-com-on-call-api
- baseURL: https://statoss.com/api/v1
  baseurl_source: declared
  description: A page's logo, favicon, own domain and who can open it. The logo and favicon are sent as the image itself, not JSON, and have no MCP tool.
  name: StatOSS Page settings API
  slug: statoss-com-page-settings-api
- baseURL: https://statoss.com/api/v1
  baseurl_source: declared
  description: Status pages and their current status.
  name: StatOSS Pages API
  slug: statoss-com-pages-api
- baseURL: https://statoss.com/api/v1
  baseurl_source: declared
  description: The products a team runs. Each holds status pages and apps, and every page and app is in exactly one.
  name: StatOSS Projects API
  slug: statoss-com-projects-api
- baseURL: https://statoss.com/api/v1
  baseurl_source: declared
  description: Releases read from events or made by sentry-cli, and the source map bundles uploaded for them.
  name: StatOSS Releases API
  slug: statoss-com-releases-api
- baseURL: https://statoss.com/api/v1
  baseurl_source: declared
  description: 'A page''s subscribers: email addresses that confirm, and webhooks and channels the owner adds.'
  name: StatOSS Subscribers API
  slug: statoss-com-subscribers-api
- baseURL: https://statoss.com/api/v1
  baseurl_source: declared
  description: The people on the account, invitations, and roles. For the owner and admins.
  name: StatOSS Team API
  slug: statoss-com-team-api
- baseURL: https://statoss.com/api/v1
  baseurl_source: declared
  description: 'Saved views: a search and the filter bar kept under a name for the team, in Logs, Issues and Explore.'
  name: StatOSS Views API
  slug: statoss-com-views-api
artifact_total: 41
common:
- group: other
  href: https://artifacts.apis.io/statoss-com/capabilities/statoss-com-capability-edges.yml
  title: StatOSS Business Capability Map
  type: CapabilityMap
  url: capabilities/statoss-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/statoss-com/agentic-access/statoss-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/statoss-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/statoss-com/plans/statoss-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/statoss-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/statoss-com/rules/statoss-com-rules.yml
  title: ''
  type: Spectral
  url: rules/statoss-com-rules.yml
- group: design
  href: https://artifacts.apis.io/statoss-com/json-ld/statoss-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/statoss-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/statoss-com/vocabulary/statoss-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/statoss-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/statoss-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/statoss-com/data-model/statoss-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/statoss-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/statoss-com/changelog/statoss-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/statoss-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/statoss-com/errors/statoss-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/statoss-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/statoss-com/conformance/statoss-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/statoss-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/statoss-com/llms/statoss-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/statoss-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/statoss-com/well-known/statoss-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/statoss-com-security.txt
- group: agent
  href: https://artifacts.apis.io/statoss-com/well-known/statoss-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/statoss-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/statoss-com/hosts/statoss-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/statoss-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/statoss-com/vendors/statoss-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/statoss-com-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://statoss.com/integrations/webhook
- group: commercial
  title: ''
  type: TermsOfService
  url: https://statoss.com/terms
- group: auth
  title: ''
  type: Security
  url: https://statoss.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://statoss.com/privacy
- group: start
  title: ''
  type: Login
  url: https://statoss.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://statoss.com/changelog
- group: auth
  href: https://artifacts.apis.io/statoss-com/authentication/statoss-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/statoss-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/statoss-com/security/statoss-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/statoss-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/statoss-com/security/statoss-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/statoss-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/statoss-com/security/statoss-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/statoss-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://statoss.com/
- group: docs
  title: ''
  type: Documentation
  url: https://statoss.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://statoss.com/docs/api
- group: commercial
  title: ''
  type: Pricing
  url: https://statoss.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://statoss.com/support
created: '2026-11-25'
description: StatOSS provides a platform for status pages, uptime monitoring, on‑call alerting, error tracking and log aggregation. Users can create status pages that display real‑time checks from multiple regions, set up alerts that repeat until acknowledged, and integrate with Slack, Discord, Microsoft Teams, PagerDuty and other services. The service includes monitoring of websites, TCP ports, DNS, ping, SSL certificates and cron jobs, with customizable dashboards and API access for sending errors and logs from applications.
json_schemas:
- name: AlertRule
  property_count: 27
  slug: statoss-com-alert-rule
- name: IssueDetail
  property_count: 29
  slug: statoss-com-issue-detail
- name: Issue
  property_count: 25
  slug: statoss-com-issue
- name: LogAlert
  property_count: 29
  slug: statoss-com-log-alert
- name: MonitorInput
  property_count: 27
  slug: statoss-com-monitor-input
- name: Monitor
  property_count: 34
  slug: statoss-com-monitor
jsonld:
- class_count: 108
  name: Statoss Com Context
  property_count: 357
  slug: statoss-com-context
layout: provider
modified: '2026-11-25'
name: StatOSS
nav: Providers
network: true
overview: 'StatOSS publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Agents API, Alert destinations API, Alert rules API, and 20 more. Tagged areas include Company, Monitoring, Uptime, Alerts, and Logging.


  The StatOSS catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  StatOSS''s developer surface includes changelog, authentication, documentation, API reference, pricing, support, and 25 more developer resources.'
plans:
- name: StatOSS Plans Pricing
  plan_count: 3
  slug: statoss-com-plans-pricing
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: StatOSS API Rules
  rule_count: 58
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 9
  slug: statoss-com-rules
score:
  band: strong
  composite: 58.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 52.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.71
  coverage:
    artifact_dirs: 23
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 68.4
    developer_ergonomics: 34.3
    discoverability: 80.4
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 23
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: StatOSS Authentication
  slug: statoss-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: StatOSS Domain Security
  slug: statoss-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: StatOSS Vulnerability Disclosure
  slug: statoss-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: StatOSS Trust Center
  slug: statoss-com-trust-center
  summary_line: trust center published
skill_count: 4
skills:
- name: statoss-com-alert-rule-create-and-retrieve
  slug: statoss-com-alert-rule-create-and-retrieve
  url: https://artifacts.apis.io/statoss-com/skills/statoss-com-alert-rule-create-and-retrieve.md
- name: statoss-com-create-and-retrieve-project
  slug: statoss-com-create-and-retrieve-project
  url: https://artifacts.apis.io/statoss-com/skills/statoss-com-create-and-retrieve-project.md
- name: statoss-com-create-and-test-alert-destination
  slug: statoss-com-create-and-test-alert-destination
  url: https://artifacts.apis.io/statoss-com/skills/statoss-com-create-and-test-alert-destination.md
- name: statoss-com-manage-subscribers
  slug: statoss-com-manage-subscribers
  url: https://artifacts.apis.io/statoss-com/skills/statoss-com-manage-subscribers.md
slug: statoss-com
tags:
- Company
- Monitoring
- Uptime
- Alerts
- Logging
website: https://statoss.com/
---
