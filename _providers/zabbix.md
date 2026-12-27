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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Zabbix Agentic Access
  operation_count: 20
  slug: zabbix-agentic-access
  summary_line: 20 operations · 11 acting
api_count: 1
apis:
- baseURL: https://{host}/zabbix/api_jsonrpc.php
  baseurl_source: declared
  description: Action configuration for alerting and automation
  name: Zabbix Actions API
  phrasing_intents:
  - id: action-get
    intent: List alerting actions
    question: Which actions control alerting or command execution?
  - id: action-create
    intent: Create a new action
    question: How do I set up a new alerting action?
  phrasing_ops: 2
  slug: zabbix-actions-api
- baseURL: https://{host}/zabbix/api_jsonrpc.php
  baseurl_source: declared
  description: User login and session management
  name: Zabbix Authentication API
  phrasing_intents:
  - id: user-login
    intent: Log in to the Zabbix API and get a session token
    question: How do I authenticate to the Zabbix API and get a session token?
  - id: user-logout
    intent: Log out and invalidate my session
    question: How do I end my current session and revoke my token?
  phrasing_ops: 2
  slug: zabbix-authentication-api
- baseURL: https://{host}/zabbix/api_jsonrpc.php
  baseurl_source: declared
  description: Event retrieval and acknowledgement
  name: Zabbix Events API
  phrasing_intents:
  - id: event-get
    intent: List events and triggers
    question: Can I list trigger events that are still unresolved?
  - id: event-acknowledge
    intent: Acknowledge an event
    question: How do I acknowledge an alerting event so I don't keep getting notifications?
  phrasing_ops: 2
  slug: zabbix-events-api
- baseURL: https://{host}/zabbix/api_jsonrpc.php
  baseurl_source: declared
  description: Historical monitoring data
  name: Zabbix History API
  phrasing_intents:
  - id: history-get
    intent: Get historical monitoring data for items
    question: How do I pull historical values for a Zabbix item over a time range?
  phrasing_ops: 1
  slug: zabbix-history-api
- baseURL: https://{host}/zabbix/api_jsonrpc.php
  baseurl_source: declared
  description: Host group management
  name: Zabbix Host Groups API
  phrasing_intents:
  - id: hostgroup-get
    intent: List host groups
    question: Which host groups exist in my Zabbix setup?
  - id: hostgroup-create
    intent: Create host groups
    question: How do I create a new host group for my hosts?
  phrasing_ops: 2
  slug: zabbix-host-groups-api
- baseURL: https://{host}/zabbix/api_jsonrpc.php
  baseurl_source: declared
  description: Host configuration and management
  name: Zabbix Hosts API
  phrasing_intents:
  - id: host-get
    intent: List monitored hosts
    question: Which hosts are monitored in Zabbix?
  - id: host-create
    intent: Add a monitored host
    question: How do I add a new server to be monitored?
  - id: host-update
    intent: Update a monitored host
    question: How do I change an existing host's name or group?
  - id: host-delete
    intent: Delete a monitored host
    question: How do I remove a host from monitoring?
  phrasing_ops: 4
  slug: zabbix-hosts-api
- baseURL: https://{host}/zabbix/api_jsonrpc.php
  baseurl_source: declared
  description: Monitoring item configuration
  name: Zabbix Items API
  phrasing_intents:
  - id: item-get
    intent: List monitoring items
    question: Which items are being monitored on a host?
  - id: item-create
    intent: Create a monitoring item
    question: How do I add a new item to monitor on a host?
  phrasing_ops: 2
  slug: zabbix-items-api
- baseURL: https://{host}/zabbix/api_jsonrpc.php
  baseurl_source: declared
  description: Active problem retrieval
  name: Zabbix Problems API
  phrasing_intents:
  - id: problem-get
    intent: List active problems
    question: Which hosts are currently affected by active problems?
  phrasing_ops: 1
  slug: zabbix-problems-api
- baseURL: https://{host}/zabbix/api_jsonrpc.php
  baseurl_source: declared
  description: Trigger configuration and management
  name: Zabbix Triggers API
  phrasing_intents:
  - id: trigger-get
    intent: List triggers
    question: Which triggers are firing in Zabbix right now?
  - id: trigger-create
    intent: Create a trigger
    question: How do I create a new monitoring trigger?
  phrasing_ops: 2
  slug: zabbix-triggers-api
- baseURL: https://{host}/zabbix/api_jsonrpc.php
  baseurl_source: declared
  description: User account management
  name: Zabbix Users API
  phrasing_intents:
  - id: user-get
    intent: List Zabbix users
    question: Which users exist in my Zabbix instance?
  - id: user-create
    intent: Create a Zabbix user
    question: How do I add a new user to Zabbix?
  phrasing_ops: 2
  slug: zabbix-users-api
artifact_total: 50
collections:
- collection_type: open
  name: Zabbix Actions API
  slug: open-zabbix-actions-api
- collection_type: open
  name: Zabbix Actions Authentication API
  slug: open-zabbix-authentication-api
- collection_type: open
  name: Zabbix Actions Events API
  slug: open-zabbix-events-api
- collection_type: open
  name: Zabbix Actions History API
  slug: open-zabbix-history-api
- collection_type: open
  name: Zabbix Actions Host Groups API
  slug: open-zabbix-host-groups-api
- collection_type: open
  name: Zabbix Actions Hosts API
  slug: open-zabbix-hosts-api
- collection_type: open
  name: Zabbix Actions Items API
  slug: open-zabbix-items-api
- collection_type: open
  name: Zabbix Actions Problems API
  slug: open-zabbix-problems-api
- collection_type: open
  name: Zabbix Actions Triggers API
  slug: open-zabbix-triggers-api
- collection_type: open
  name: Zabbix Actions Users API
  slug: open-zabbix-users-api
- collection_type: open
  name: Zabbix API
  slug: open-zabbix
common:
- group: commercial
  href: https://artifacts.apis.io/zabbix/plans/zabbix-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zabbix-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/zabbix/rate-limits/zabbix-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zabbix-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zabbix/finops/zabbix-finops.yml
  title: ''
  type: FinOps
  url: finops/zabbix-finops.yml
- group: other
  href: https://artifacts.apis.io/zabbix/capabilities/zabbix-capability-edges.yml
  title: Zabbix Business Capability Map
  type: CapabilityMap
  url: capabilities/zabbix-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.zabbix.com/
- group: agent
  href: https://artifacts.apis.io/zabbix/agentic-access/zabbix-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zabbix-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/zabbix/security/zabbix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zabbix-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/zabbix/authentication/zabbix-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zabbix-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://www.zabbix.com
- group: company
  title: ''
  type: Blog
  url: https://blog.zabbix.com
- group: build
  title: ''
  type: GitHub
  url: https://github.com/zabbix/zabbix
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/zabbix
- group: other
  title: ''
  type: Docker
  url: https://github.com/zabbix/zabbix-docker
- group: build
  title: ''
  type: AnsibleCollection
  url: https://github.com/zabbix/ansible-collection
- group: operate
  title: ''
  type: CommunityTemplates
  url: https://github.com/zabbix/community-templates
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/zabbix
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zabbix.com/privacy_policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zabbix.com/terms_of_use
- group: other
  title: ''
  type: Download
  url: https://www.zabbix.com/download
- group: build
  title: ''
  type: Integrations
  url: https://www.zabbix.com/integrations
- group: other
  href: https://artifacts.apis.io/zabbix/privacy/zabbix-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zabbix-privacy-policy.yml
created: '2024-01-01'
description: Zabbix is an enterprise-class open source distributed monitoring solution for networks and applications. Zabbix enables real-time monitoring of millions of metrics collected from tens of thousands of servers, virtual machines, and network devices. The Zabbix API provides JSON-RPC 2.0 access for programmatically managing host configurations, collecting monitoring data, and automating operations.
examples:
- key_count: 2
  name: Zabbix History Get Example
  slug: zabbix-history-get-example
- key_count: 2
  name: Zabbix Host Get Example
  slug: zabbix-host-get-example
- key_count: 2
  name: Zabbix Problem Get Example
  slug: zabbix-problem-get-example
features:
- name: Host Monitoring
- name: Network Monitoring
- name: Application Monitoring
- name: Cloud Monitoring
- name: Agent-Based Collection
- name: Agentless Collection (SNMP, IPMI, JMX)
- name: Triggers and Alerting
- name: Dashboards and Visualizations
- name: Historical Data Storage
- name: Scalable Distributed Monitoring
- name: Auto Discovery
- name: API Automation
finops:
- has_sources: false
  method: generated
  name: Zabbix Finops
  primary_unit: request
  service_category: API
  slug: zabbix-finops
  template: true
image: https://www.zabbix.com/assets/img/logo/zabbix_logo.png
integrations:
- name: Ansible Collection
- name: Docker / Kubernetes
- name: Grafana Plugin
- name: Slack Notifications
- name: PagerDuty Integration
- name: Jira Integration
- name: ServiceNow Integration
layout: provider
modified: '2026-05-19'
name: Zabbix
nav: Providers
network: true
overview: 'Zabbix publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Actions API, Authentication API, Events API, and 7 more. Tagged areas include Monitoring, Infrastructure, Networks, Alerting, and Open Source.


  The Zabbix catalog on APIs.io includes 1 Spectral governance ruleset.


  Zabbix''s developer surface includes authentication, developer portal, engineering blog, GitHub presence, and 17 more developer resources.'
plans:
- name: Zabbix Plans Pricing
  plan_count: 3
  slug: zabbix-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 5
  name: Zabbix Rate Limits
  slug: zabbix-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 11
  extends: []
  name: Zabbix API Rules
  rule_count: 11
  severity_counts:
    error: 7
    hint: 0
    info: 0
    warn: 4
  slug: zabbix-rules
score:
  band: thin
  composite: 33.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 15.1
      score: 13.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.58
  coverage:
    artifact_dirs: 23
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 7.6
    contract_quality: 52.9
    developer_ergonomics: 32.6
    discoverability: 66.1
    operational_transparency: 26.2
  previous_composite: 33.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 10
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/zabbix/zabbix-2026-06-20T201756.png
security:
- kind: authentication
  name: Zabbix Authentication
  slug: zabbix-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Zabbix Domain Security
  slug: zabbix-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zabbix
tags:
- Monitoring
- Infrastructure
- Networks
- Alerting
- Open Source
- Observability
website: https://www.zabbix.com/
---
