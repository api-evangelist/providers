---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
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
    agentic_access: derived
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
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
  score: 42.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Gamesight Agentic Access
  operation_count: 14
  slug: gamesight-agentic-access
  summary_line: 14 operations · 7 acting
api_count: 2
apis:
- baseURL: https://api.ingest.marketing.gamesight.io
  baseurl_source: declared
  description: The Measurement API from Gamesight — 3 operation(s) for measurement.
  name: Gamesight Measurement API
  phrasing_intents:
  - id: measurement-api-events
    intent: Send a single in-game event
    question: How do I send one player's in-game event to Gamesight?
  - id: eventsbatch
    intent: Send a batch of in-game events
    question: Can I send many in-game events in one request?
  - id: do_not_track
    intent: Opt a user out of tracking
    question: How do I stop tracking a player's data for my game?
  - id: get_do_not_track
    intent: Check a user's do-not-track status
    question: Is a particular user opted out of tracking for my game?
  phrasing_ops: 4
  slug: gamesight-measurement-api
- baseURL: https://api.marketing.gamesight.io
  baseurl_source: declared
  description: The Reporting API from Gamesight — 9 operation(s) for reporting.
  name: Gamesight Reporting API
  phrasing_intents:
  - id: stats-v3
    intent: Pull campaign stats for a game
    question: How do I get campaign stats for a single game?
  - id: reportinggoals
    intent: Pull goal triggers for a game
    question: How do I see which goals a player triggered in a game?
  - id: games
    intent: List games
    question: Which games do I have reporting access to?
  - id: trackers
    intent: List tracking tags
    question: What trackers are set up in my reporting account?
  - id: trackers-1
    intent: Create a tracker
    question: How do I create a tracker for a campaign?
  - id: goal_types
    intent: List goal types
    question: What goal types can I report on?
  - id: audit_logs
    intent: Pull audit logs for an organization
    question: Who changed what in my organization?
  - id: reportingusersevents
    intent: Get a player's events in a game
    question: What events has a specific player triggered in a game?
  phrasing_ops: 10
  slug: gamesight-reporting-api
artifact_total: 16
collections:
- collection_type: open
  name: Gamesight Measurement API
  slug: open-gamesight-measurement-api
- collection_type: open
  name: Gamesight Measurement Reporting API
  slug: open-gamesight-reporting-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.gamesight.io/rss/
- group: other
  href: https://artifacts.apis.io/gamesight/overlays/gamesight-measurement-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/gamesight-measurement-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/gamesight/security/gamesight-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gamesight-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/gamesight/agentic-access/gamesight-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gamesight-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/gamesight/authentication/gamesight-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gamesight-authentication.yml
- group: agent
  href: https://artifacts.apis.io/gamesight/mcp/gamesight-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gamesight-mcp.yml
- group: agent
  href: https://artifacts.apis.io/gamesight/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/gamesight/llms/gamesight-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gamesight-llms.txt
- group: design
  href: https://artifacts.apis.io/gamesight/conformance/gamesight-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gamesight-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://gamesight.io/gdpr
- group: auth
  href: https://artifacts.apis.io/gamesight/security/gamesight-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/gamesight-trust-center.yml
- group: design
  href: https://artifacts.apis.io/gamesight/errors/gamesight-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gamesight-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gamesight/lifecycle/gamesight-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gamesight-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.gamesight.io/
- group: operate
  href: https://artifacts.apis.io/gamesight/rate-limits/gamesight-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gamesight-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/gamesight/conventions/gamesight-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gamesight-conventions.yml
- group: operate
  href: https://artifacts.apis.io/gamesight/changelog/gamesight-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gamesight-changelog.yml
- group: design
  href: https://artifacts.apis.io/gamesight/components/gamesight-components.yml
  title: ''
  type: Components
  url: components/gamesight-components.yml
- group: design
  href: https://artifacts.apis.io/gamesight/data-model/gamesight-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gamesight-data-model.yml
- group: start
  href: https://artifacts.apis.io/gamesight/sandbox/gamesight-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/gamesight-sandbox.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.gamesight.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.gamesight.io/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://docs.gamesight.io/reference/measurement-api-overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.gamesight.io/docs/rest-api-quick-start
- group: operate
  title: ''
  type: Support
  url: mailto:support@gamesight.io
- group: company
  title: ''
  type: Blog
  url: https://blog.gamesight.io
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gamesight
- group: start
  title: ''
  type: SignUp
  url: https://console.gamesight.io
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gamesight.io/privacy-policy
- group: company
  title: ''
  type: Website
  url: https://gamesight.io/
- group: agent
  href: https://artifacts.apis.io/gamesight/well-known/gamesight-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gamesight-well-known.yml
- group: auth
  href: https://artifacts.apis.io/gamesight/scopes/gamesight-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/gamesight-scopes.yml
- group: build
  href: https://artifacts.apis.io/gamesight/packages/gamesight-packages.yml
  title: ''
  type: Packages
  url: packages/gamesight-packages.yml
- group: build
  href: https://artifacts.apis.io/gamesight/packages/gamesight-packages.yml
  title: ''
  type: SDKs
  url: packages/gamesight-packages.yml
- group: commercial
  href: https://artifacts.apis.io/gamesight/plans/gamesight-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gamesight-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/gamesight/privacy/gamesight-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gamesight-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gamesight/compliance/gamesight-compliance.yml
  title: ''
  type: Attestations
  url: compliance/gamesight-compliance.yml
created: '2026-07-17'
description: Gamesight is a performance marketing platform for PC and console games, giving game publishers the data, technology, and expertise to reach players across a title's lifecycle. Its Marketing Measurement suite delivers attribution for PC, console, and web games, cost aggregation from ad networks, and incrementality testing, while its Creator Marketing products run influencer campaigns, creator programs, and creator-led playtests. Developers integrate via a REST Measurement (ingest) API that streams in-game events with device identifiers, a Reporting API that pulls marketing analytics into a data warehouse, and a web measurement JavaScript SDK. The platform processes over a billion gaming data points daily and is SOC 2, GDPR, and CCPA compliant.
finops:
- has_sources: true
  method: derived
  name: Gamesight Finops
  primary_unit: ''
  service_category: ''
  slug: gamesight-finops
  template: true
image: https://console.gamesight.io/images/meta/gamesight-facebook.png
layout: provider
mcp_servers:
- description: Remote MCP server at console.gamesight.io over HTTP.
  name: Gamesight MCP Server
  slug: gamesight-mcp-server
modified: '2026-10-06'
name: Gamesight
nav: Providers
network: true
overview: 'Gamesight publishes 2 API contracts indexed on the [APIs.io](https://apis.io/) network: Measurement API and Reporting API. Tagged areas include Company, Gaming, Marketing, Analytics, and Attribution.


  The Gamesight catalog on APIs.io includes 1 Spectral governance ruleset.


  Gamesight''s developer surface includes authentication, changelog, sandbox, documentation, API reference, getting-started guide, support, and 30 more developer resources.'
plans:
- name: Gamesight Plans Pricing
  plan_count: 0
  slug: gamesight-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 2
  name: Gamesight Rate Limits
  slug: gamesight-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Gamesight API Rules
  rule_count: 51
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 2
  slug: gamesight-rules
score:
  band: developing
  composite: 51.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.46
  coverage:
    artifact_dirs: 37
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 31.8
    contract_quality: 55.3
    developer_ergonomics: 61.0
    discoverability: 73.2
    operational_transparency: 52.4
  previous_composite: 51.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/gamesight/gamesight-2026-07-25T215419.png
security:
- kind: authentication
  name: Gamesight Authentication
  slug: gamesight-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Gamesight Domain Security
  slug: gamesight-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Gamesight Trust Center
  slug: gamesight-trust-center
  summary_line: SOC 2, GDPR, CCPA
skill_count: 3
skills:
- name: Handle a Gamesight GDPR/CCPA request
  slug: gamesight-gdpr-forget-user
  url: https://artifacts.apis.io/gamesight/skills/gamesight-gdpr-forget-user.md
- name: Send Gamesight measurement events
  slug: gamesight-measure-events
  url: https://artifacts.apis.io/gamesight/skills/gamesight-measure-events.md
- name: Pull Gamesight marketing analytics
  slug: gamesight-pull-marketing-stats
  url: https://artifacts.apis.io/gamesight/skills/gamesight-pull-marketing-stats.md
slug: gamesight
tags:
- Company
- Gaming
- Marketing
- Analytics
- Attribution
- Measurements
- Advertising
- Creators
- Game Development
website: https://gamesight.io/
---
