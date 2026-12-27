---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 45.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 36
  human_in_the_loop: 0
  name: puzaricloud-in Agentic Access
  operation_count: 68
  slug: puzaricloud-in-agentic-access
  summary_line: 68 operations · 36 acting
api_count: 1
apis:
- description: The config API from puzaricloud-in — 2 operation(s) for config.
  name: puzaricloud-in Config API
  phrasing_intents:
  - id: export_config_api_v1_config_get
    intent: Export monitors as code
    question: How do I get every monitor in my workspace as a YAML or JSON file I can commit to git?
  - id: apply_config_api_v1_config_put
    intent: Apply a monitors-as-code file
    question: How do I apply a YAML or JSON monitors-as-code file to change my monitors?
  - id: example_config_api_v1_config_example_get
    intent: Get a commented example config
    question: What does a commented example config file look like with every monitor mode and its fields?
  phrasing_ops: 3
  slug: puzaricloud-in-config-api
- description: The heartbeats API from puzaricloud-in — 5 operation(s) for heartbeats.
  name: puzaricloud-in Heartbeats API
  phrasing_intents:
  - id: ping_ping__token__post
    intent: Record a heartbeat ping (success)
    question: Can I post a success ping to a job token?
  - id: getPingByToken
    intent: Record a heartbeat ping (success)
    question: How do I send a heartbeat ping to mark a job as finished?
  - id: headPingByToken
    intent: Check a heartbeat ping (success)
    question: Is there a success ping for this job token?
  - id: ping_start_ping__token__start_post
    intent: Record a heartbeat ping (job started)
    question: Can I post a job-started ping to a token?
  - id: getPingByTokenStart
    intent: Record a heartbeat ping (job started)
    question: How do I record that a job has started?
  - id: headPingByTokenStart
    intent: Check a heartbeat ping (job started)
    question: Is there a job-started ping for this token?
  - id: ping_log_ping__token__log_post
    intent: Record a heartbeat log entry
    question: Can I post a heartbeat log entry to a token?
  - id: getPingByTokenLog
    intent: Record a heartbeat log entry
    question: How do I log a message from a job without changing its state?
  phrasing_ops: 15
  slug: puzaricloud-in-heartbeats-api
- description: The licensing API from puzaricloud-in — 2 operation(s) for licensing.
  name: puzaricloud-in Licensing API
  phrasing_intents:
  - id: activate_api_v1_license_activate_post
    intent: Register a self-hosted instance with a claim key
    question: How do I activate a self-hosted license with its claim key?
  - id: refresh_api_v1_license_refresh_post
    intent: Get a renewed license key while subscribed
    question: How do I renew the license key on a self-hosted installation?
  phrasing_ops: 2
  slug: puzaricloud-in-licensing-api
- description: The monitors API from puzaricloud-in — 14 operation(s) for monitors.
  name: puzaricloud-in Monitors API
  phrasing_intents:
  - id: me_api_v1_me_get
    intent: See which user I am authenticated as
    question: Which Vigil user am I authenticated as?
  - id: list_monitors_api_v1_monitors_get
    intent: List my monitors
    question: What uptime monitors do I have set up?
  - id: create_monitor_api_v1_monitors_post
    intent: Create a new monitor
    question: How do I set up a new uptime check for my website?
  - id: get_monitor_api_v1_monitors__monitor_id__get
    intent: Get a monitor's settings
    question: What URL and interval does a specific monitor check?
  - id: patch_monitor_api_v1_monitors__monitor_id__patch
    intent: Pause, rename or mute a monitor
    question: How do I pause a monitor without deleting it?
  - id: delete_monitor_api_v1_monitors__monitor_id__delete
    intent: Delete a monitor
    question: How do I remove a monitor I no longer need?
  - id: check_now_api_v1_monitors__monitor_id__check_post
    intent: Run a monitor check right away
    question: Can I trigger a monitor check immediately instead of waiting for its next run?
  - id: list_checks_api_v1_monitors__monitor_id__checks_get
    intent: View a monitor's check history
    question: What has a monitor returned in its recent checks?
  phrasing_ops: 17
  slug: puzaricloud-in-monitors-api
- description: The Partner API API from puzaricloud-in — 4 operation(s) for partner api.
  name: puzaricloud-in Partner API
  phrasing_intents:
  - id: create_client_api_v1_partner_clients_post
    intent: Create a client workspace
    question: How do I onboard a new client as a partner?
  - id: list_clients_api_v1_partner_clients_get
    intent: List my client workspaces with usage
    question: Which of my client workspaces are using Vigil?
  - id: get_client_api_v1_partner_clients__client_id__get
    intent: Get a partner client's workspace
    question: What status does a partner client workspace report?
  - id: patch_client_api_v1_partner_clients__client_id__patch
    intent: Rename, suspend or unsuspend a client
    question: Can I rename a client workspace or suspend it?
  - id: delete_client_api_v1_partner_clients__client_id__delete
    intent: Delete a client and everything in it
    question: How do I offboard a client and remove all their monitors?
  - id: login_link_api_v1_partner_clients__client_id__login_link_post
    intent: Get a one-time login link to a client workspace
    question: How do I send a client a one-time login link to their workspace?
  - id: usage_api_v1_partner_usage_get
    intent: Check partner usage against plan caps
    question: How close am I to my partner plan's caps?
  phrasing_ops: 7
  slug: puzaricloud-in-partner-api-api
- description: The private locations API from puzaricloud-in — 3 operation(s) for private locations.
  name: puzaricloud-in private locations API
  phrasing_intents:
  - id: agent_pull_api_v1_agent_pull_post
    intent: Fetch monitors due for a location
    question: Which monitors does a location agent need to check right now?
  - id: agent_report_api_v1_agent_report_post
    intent: Report monitor check results
    question: How does an agent send back the results of its checks?
  - id: agent_snmp_api_v1_agent_snmp_post
    intent: Report SNMP poll results
    question: How does an agent report the results of an SNMP poll?
  phrasing_ops: 3
  slug: puzaricloud-in-private-locations-api
- description: The resources API from puzaricloud-in — 9 operation(s) for resources.
  name: puzaricloud-in Resources API
  phrasing_intents:
  - id: put_monitor_api_v1_monitors__monitor_id__put
    intent: Replace a monitor's configuration
    question: How do I change the configuration of an existing monitor?
  - id: monitor_config_api_v1_monitors__monitor_id__config_get
    intent: Get a monitor's config-file keys
    question: What config-file keys does a monitor accept?
  - id: create_monitor_config_api_v1_monitors_config_post
    intent: Create a monitor from a config entry
    question: How do I create a monitor from a config entry?
  - id: list_channels_api_v1_channels_get
    intent: List notification channels
    question: Which notification channels are set up?
  - id: create_channel_api_v1_channels_post
    intent: Create a notification channel
    question: How do I add a new notification channel?
  - id: get_channel_api_v1_channels__channel_id__get
    intent: Get a notification channel
    question: What kind and config does a channel have?
  - id: put_channel_api_v1_channels__channel_id__put
    intent: Replace a notification channel
    question: How do I replace a channel's config?
  - id: delete_channel_api_v1_channels__channel_id__delete
    intent: Delete a notification channel
    question: How do I remove a notification channel?
  phrasing_ops: 18
  slug: puzaricloud-in-resources-api
- description: The servers API from puzaricloud-in — 3 operation(s) for servers.
  name: puzaricloud-in Servers API
  phrasing_intents:
  - id: report_api_v1_servers_report_post
    intent: Submit a single metrics sample
    question: How do I send one metrics sample from my agent to a server?
  - id: report_batch_api_v1_servers_report_batch_post
    intent: Submit queued samples after an outage
    question: How do I send a batch of metrics samples once my agent comes back up?
  - id: api_servers_api_v1_servers_list_get
    intent: List servers with latest metrics
    question: Which servers are up and what are their latest metrics?
  phrasing_ops: 3
  slug: puzaricloud-in-servers-api
artifact_total: 28
common:
- group: other
  href: https://artifacts.apis.io/puzaricloud-in/capabilities/puzaricloud-in-capability-edges.yml
  title: puzaricloud-in Business Capability Map
  type: CapabilityMap
  url: capabilities/puzaricloud-in-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/puzaricloud-in/agentic-access/puzaricloud-in-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/puzaricloud-in-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/puzaricloud-in/plans/puzaricloud-in-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/puzaricloud-in-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/puzaricloud-in/rules/puzaricloud-in-rules.yml
  title: ''
  type: Spectral
  url: rules/puzaricloud-in-rules.yml
- group: design
  href: https://artifacts.apis.io/puzaricloud-in/json-ld/puzaricloud-in-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/puzaricloud-in-context.jsonld
- group: design
  href: https://artifacts.apis.io/puzaricloud-in/vocabulary/puzaricloud-in-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/puzaricloud-in-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/puzaricloud-in/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/puzaricloud-in/data-model/puzaricloud-in-data-model.yml
  title: ''
  type: DataModel
  url: data-model/puzaricloud-in-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://puzaricloud.in/security
- group: auth
  title: ''
  type: Security
  url: https://puzaricloud.in/security#report
- group: design
  href: https://artifacts.apis.io/puzaricloud-in/errors/puzaricloud-in-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/puzaricloud-in-problem-types.yml
- group: design
  href: https://artifacts.apis.io/puzaricloud-in/conformance/puzaricloud-in-conformance.yml
  title: ''
  type: Conformance
  url: conformance/puzaricloud-in-conformance.yml
- group: agent
  href: https://artifacts.apis.io/puzaricloud-in/llms/puzaricloud-in-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/puzaricloud-in-llms.txt
- group: build
  href: https://artifacts.apis.io/puzaricloud-in/mcp/puzaricloud-in-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/puzaricloud-in-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/puzaricloud-in/mcp/puzaricloud-in-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/puzaricloud-in-mcp.yml
- group: auth
  href: https://artifacts.apis.io/puzaricloud-in/well-known/puzaricloud-in-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/puzaricloud-in-security.txt
- group: agent
  href: https://artifacts.apis.io/puzaricloud-in/well-known/puzaricloud-in-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/puzaricloud-in-well-known.yml
- group: other
  href: https://artifacts.apis.io/puzaricloud-in/hosts/puzaricloud-in-hosts.yml
  title: ''
  type: Hosts
  url: hosts/puzaricloud-in-hosts.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://puzaricloud.in/status
- group: company
  title: ''
  type: Blog
  url: https://puzaricloud.in/blog
- group: auth
  href: https://artifacts.apis.io/puzaricloud-in/security/puzaricloud-in-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/puzaricloud-in-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/puzaricloud-in/security/puzaricloud-in-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/puzaricloud-in-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/puzaricloud-in/security/puzaricloud-in-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/puzaricloud-in-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://puzaricloud.in/
- group: docs
  title: ''
  type: Documentation
  url: https://puzaricloud.in/docs
- group: docs
  title: ''
  type: APIReference
  url: https://puzaricloud.in/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://puzaricloud.in/docs
- group: operate
  title: ''
  type: Support
  url: https://puzaricloud.in/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://puzaricloud.in/pricing
- group: start
  title: ''
  type: SignUp
  url: https://puzaricloud.in/signup
- group: start
  title: ''
  type: Login
  url: https://puzaricloud.in/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://puzaricloud.in/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://puzaricloud.in/privacy
- group: commercial
  href: https://artifacts.apis.io/puzaricloud-in/terms/puzaricloud-in-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/puzaricloud-in-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/puzaricloud-in/privacy/puzaricloud-in-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/puzaricloud-in-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/puzaricloud-in/data-license/puzaricloud-in-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/puzaricloud-in-data-license.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://puzaricloud.in/openapi.json
  - status: 401
    url: https://puzaricloud.in/mcp
  - status: 200
    url: https://puzaricloud.in/
  reason: partner-login
  state: gated
created: '2026-10-30'
description: PuzariCloud makes Vigil, a monitoring service for websites, APIs, cron jobs and servers, with status pages and flat pricing. Run by one founder in India. Vigil provides uptime, API and cron monitoring with alerts via Slack, Telegram, Discord or email, unlimited seats starting at $19 (₹1,499).
finops:
- has_sources: true
  method: derived
  name: puzaricloud-in Finops
  primary_unit: ''
  service_category: ''
  slug: puzaricloud-in-finops
  template: true
image: https://puzaricloud.in/static/icon-512.png
json_schemas:
- name: AgentReport
  property_count: 11
  slug: puzaricloud-in-agent-report
- name: CheckOut
  property_count: 15
  slug: puzaricloud-in-check-out
- name: ClientIn
  property_count: 3
  slug: puzaricloud-in-client-in
- name: ClientPatch
  property_count: 3
  slug: puzaricloud-in-client-patch
- name: IncidentOut
  property_count: 10
  slug: puzaricloud-in-incident-out
- name: LoginLinkIn
  property_count: 1
  slug: puzaricloud-in-login-link-in
- name: MonitorIn
  property_count: 37
  slug: puzaricloud-in-monitor-in
- name: MonitorOut
  property_count: 27
  slug: puzaricloud-in-monitor-out
- name: StatusPageIn
  property_count: 15
  slug: puzaricloud-in-status-page-in
jsonld:
- class_count: 16
  name: Puzaricloud In Context
  property_count: 109
  slug: puzaricloud-in-context
layout: provider
mcp_servers:
- description: Remote MCP server at puzaricloud.in.
  name: puzaricloud-in MCP Server
  slug: puzaricloud-in-mcp-yml
modified: '2026-10-30'
name: puzaricloud-in
nav: Providers
network: true
overview: 'puzaricloud-in publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Config API, Heartbeats API, Licensing API, and 5 more. Tagged areas include Monitoring, Software-as-a-Service, India, and Alerts.


  The puzaricloud-in catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  puzaricloud-in''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, pricing, signup flow, and 29 more developer resources.'
plans:
- name: puzaricloud-in Plans Pricing
  plan_count: 7
  slug: puzaricloud-in-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: puzaricloud-in Rate Limits
  slug: puzaricloud-in-rate-limits
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: puzaricloud-in API Rules
  rule_count: 11
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 2
  slug: puzaricloud-in-rules
score:
  band: strong
  composite: 55.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.89
      facet: regulatory
      mean: 15.1
      score: 34.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.21
  coverage:
    artifact_dirs: 35
    catalog_earned: 64.8
    catalog_earned_first_party: 12.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 22.0
    contract_quality: 60.8
    developer_ergonomics: 41.2
    discoverability: 68.3
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/puzaricloud-in/puzaricloud-in-2026-11-03T141728.png
security:
- kind: domain-security
  name: puzaricloud-in Domain Security
  slug: puzaricloud-in-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: puzaricloud-in Vulnerability Disclosure
  slug: puzaricloud-in-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: puzaricloud-in Trust Center
  slug: puzaricloud-in-trust-center
  summary_line: GDPR
skill_count: 1
skills:
- name: list-servers
  slug: puzaricloud-in-list-servers
  url: https://artifacts.apis.io/puzaricloud-in/skills/puzaricloud-in-list-servers.md
slug: puzaricloud-in
tags:
- Monitoring
- Software-as-a-Service
- India
- Alerts
website: https://puzaricloud.in/
---
