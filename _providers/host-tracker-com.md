---
access_model:
  confidence: medium
  label: Freemium (free trial)
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API documentation for HostTracker monitoring service
  name: HostTracker API
  slug: hosttracker-api
- baseURL: https://api1.host-tracker.com
  baseurl_source: declared
  description: 'HostTracker API as documented publicly: 33 operations. Contract generated from the documentation by API Evangelist (2026-11-11); not the provider''s own document.'
  name: HostTracker API
  slug: host-tracker-com-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/host-tracker-com/plans/host-tracker-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/host-tracker-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/host-tracker-com/rules/host-tracker-com-rules.yml
  title: ''
  type: Spectral
  url: rules/host-tracker-com-rules.yml
- group: design
  href: https://artifacts.apis.io/host-tracker-com/json-ld/host-tracker-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/host-tracker-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/host-tracker-com/vocabulary/host-tracker-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/host-tracker-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/host-tracker-com/data-model/host-tracker-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/host-tracker-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/host-tracker-com/cli/host-tracker-com-cli.yml
  title: ''
  type: CLI
  url: cli/host-tracker-com-cli.yml
- group: auth
  href: https://artifacts.apis.io/host-tracker-com/authentication/host-tracker-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/host-tracker-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/host-tracker-com/conformance/host-tracker-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/host-tracker-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/host-tracker-com/llms/host-tracker-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/host-tracker-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/host-tracker-com/well-known/host-tracker-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/host-tracker-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/host-tracker-com/hosts/host-tracker-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/host-tracker-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/host-tracker-com/vendors/host-tracker-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/host-tracker-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/host-tracker-com/packages/host-tracker-com-packages.yml
  title: ''
  type: Packages
  url: packages/host-tracker-com-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.host-tracker.com/
- group: build
  title: ''
  type: SDKs
  url: https://www.host-tracker.com/en/integrations/sdk
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.host-tracker.com/en/privacy/privacypolicy
- group: start
  title: ''
  type: Login
  url: https://www.host-tracker.com/en/user/signin
- group: company
  title: ''
  type: Blog
  url: https://www.host-tracker.com/en/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.host-tracker.com/getting-started/quickstart/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.host-tracker.com/
- group: docs
  title: ''
  type: APIReference
  url: https://www.host-tracker.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/host-tracker-com/security/host-tracker-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/host-tracker-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://host-tracker.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://host-tracker.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.host-tracker.com/.well-known/agent-skills/index.json
created: '2026-11-11'
description: HostTracker provides website and uptime monitoring services from over 300 locations worldwide. It checks HTTP, API, SSL, port and ping endpoints, and offers alerts via phone call, SMS, and Slack. Users can start with a 30‑day free trial without needing a credit card, making it suitable for developers and businesses seeking reliable uptime insights.
image: https://www.host-tracker.com/img/social-card.png
json_schemas:
- name: GetAgentResponse
  property_count: 4
  slug: host-tracker-com-get-agent-response
- name: PostMonitorBulkRequest
  property_count: 1
  slug: host-tracker-com-post-monitor-bulk-request
- name: PostMonitorRequest
  property_count: 6
  slug: host-tracker-com-post-monitor-request
- name: PostSubscriptionsResponse
  property_count: 4
  slug: host-tracker-com-post-subscriptions-response
- name: PostTasksHttpResponse
  property_count: 4
  slug: host-tracker-com-post-tasks-http-response
- name: PostWebhookRequest
  property_count: 3
  slug: host-tracker-com-post-webhook-request
jsonld:
- class_count: 14
  name: Host Tracker Com Context
  property_count: 30
  slug: host-tracker-com-context
layout: provider
modified: '2026-11-11'
name: HostTracker
nav: Providers
network: true
overview: 'HostTracker is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Monitoring, Uptime, Websites, Alerts, and Software-as-a-Service.


  The HostTracker catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  HostTracker''s developer surface includes CLI, authentication, engineering blog, getting-started guide, documentation, API reference, and 19 more developer resources.'
plans:
- name: HostTracker Plans Pricing
  plan_count: 9
  slug: host-tracker-com-plans-pricing
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: HostTracker API Rules
  rule_count: 45
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 5
  slug: host-tracker-com-rules
score:
  band: developing
  composite: 41.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    base: 41.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.19
  coverage:
    artifact_dirs: 23
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 64.4
    discoverability: 75.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/host-tracker-com/host-tracker-com-2026-12-08T215105.png
security:
- kind: authentication
  name: HostTracker Authentication
  slug: host-tracker-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: HostTracker Domain Security
  slug: host-tracker-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: host-tracker-com
tags:
- Monitoring
- Uptime
- Websites
- Alerts
- Software-as-a-Service
website: https://host-tracker.com/
---
