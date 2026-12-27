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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
  score: 49.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://app.pingstack.io/api/v1
  baseurl_source: declared
  description: The Pingstack automation API is an account-scoped JSON REST API for reading account capabilities and members, creating, updating, pausing, resuming and deleting monitoring checks, reading check histor
  name: Pingstack REST API
  slug: pingstack-rest-api
- description: 'Pingstack hosts a remote Model Context Protocol server over Streamable HTTP at app.pingstack.io/mcp that exposes the same account operations as the REST API as MCP tools, so assistants such as Claude '
  name: Pingstack MCP Server
  slug: pingstack-mcp-server
artifact_total: 21
asyncapis:
- description: ''
  name: Pingstack Io Webhooks
  slug: pingstack-io-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/pingstack-io/rate-limits/pingstack-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pingstack-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pingstack-io/plans/pingstack-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pingstack-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pingstack-io/rules/pingstack-io-rules.yml
  title: ''
  type: Spectral
  url: rules/pingstack-io-rules.yml
- group: design
  href: https://artifacts.apis.io/pingstack-io/json-ld/pingstack-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pingstack-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/pingstack-io/vocabulary/pingstack-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pingstack-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pingstack-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pingstack-io/asyncapi/pingstack-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/pingstack-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/pingstack-io/data-model/pingstack-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pingstack-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/pingstack-io/cli/pingstack-io-cli.yml
  title: ''
  type: CLI
  url: cli/pingstack-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/pingstack-io/changelog/pingstack-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pingstack-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/pingstack-io/conventions/pingstack-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/pingstack-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/pingstack-io/conventions/pingstack-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pingstack-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/pingstack-io/authentication/pingstack-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pingstack-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pingstack-io/scopes/pingstack-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/pingstack-io-scopes.yml
- group: operate
  href: https://artifacts.apis.io/pingstack-io/lifecycle/pingstack-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/pingstack-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pingstack-io/lifecycle/pingstack-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pingstack-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pingstack-io/errors/pingstack-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pingstack-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pingstack-io/conformance/pingstack-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pingstack-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pingstack-io/llms/pingstack-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pingstack-io-llms.txt
- group: build
  href: https://artifacts.apis.io/pingstack-io/mcp/pingstack-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/pingstack-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/pingstack-io/mcp/pingstack-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pingstack-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pingstack-io/well-known/pingstack-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pingstack-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/pingstack-io/hosts/pingstack-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pingstack-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/pingstack-io/integrations/pingstack-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pingstack-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pingstack-io/vendors/pingstack-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pingstack-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/pingstack-io/packages/pingstack-io-packages.yml
  title: ''
  type: SDKs
  url: packages/pingstack-io-packages.yml
- group: build
  href: https://artifacts.apis.io/pingstack-io/packages/pingstack-io-packages.yml
  title: ''
  type: Packages
  url: packages/pingstack-io-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://pingstack.io/integration/webhooks/
- group: company
  title: ''
  type: Newsroom
  url: https://pingstack.io/press/pingstack-logo-pack.zip
- group: auth
  href: https://artifacts.apis.io/pingstack-io/security/pingstack-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pingstack-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pingstack-io/security/pingstack-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pingstack-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pingstack.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pingstack.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.pingstack.io/api/quickstart/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.pingstack.io/api/operations/
- group: company
  title: ''
  type: Blog
  url: https://pingstack.io/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://pingstack.io/changelog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pingstack-io
- group: start
  title: ''
  type: Login
  url: https://app.pingstack.io/login
- group: start
  title: ''
  type: SignUp
  url: https://app.pingstack.io/signup
- group: commercial
  title: ''
  type: Pricing
  url: https://pingstack.io/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pingstack.io/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pingstack.io/terms-conditions/
- group: operate
  title: ''
  type: Support
  url: https://support.pingstack.io/
- group: auth
  title: ''
  type: Security
  url: https://pingstack.io/security/
- group: build
  title: ''
  type: Integrations
  url: https://pingstack.io/integration/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://pingstack.io/privacy-policy/
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://pingstack.io/privacy-policy/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.pingstack.io/mcp
  - status: 200
    url: https://pingstack.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: Pingstack is a monitoring service that alerts teams when a scheduled job stops running, a website, API or TCP port goes down, a DNS record changes, or an SSL certificate or domain is about to expire. It routes alerts to notification groups and rosters over email, Slack, Microsoft Teams, Discord, webhooks, phone calls, PagerDuty and Jira, publishes dashboards as public status pages, and exposes an account-scoped REST automation API at app.pingstack.io/api/v1 plus a hosted remote MCP server so AI assistants can create checks and read incidents, uptime and latency. Pingstack is operated by Atomic Van, LLC.
image: https://pingstack.io/og/home.png
json_schemas:
- name: GetApiV1CapabilitiesResponse
  property_count: 24
  slug: pingstack-io-get-api-v1-capabilities-response
- name: GetChecksIdMetricsResponse
  property_count: 13
  slug: pingstack-io-get-checks-id-metrics-response
- name: GetChecksIdUptimeResponse
  property_count: 9
  slug: pingstack-io-get-checks-id-uptime-response
- name: PatchChecksIdRequest
  property_count: 10
  slug: pingstack-io-patch-checks-id-request
- name: PostApiV1ChecksRequest
  property_count: 8
  slug: pingstack-io-post-api-v1-checks-request
- name: PostDashboardsRequest
  property_count: 8
  slug: pingstack-io-post-dashboards-request
jsonld:
- class_count: 44
  name: Pingstack Io Context
  property_count: 117
  slug: pingstack-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at app.pingstack.io over streamable HTTP requiring OAuth; 35 tools listed.
  name: Pingstack
  slug: pingstack
modified: '2026-12-25'
name: Pingstack
nav: Providers
network: true
overview: 'Pingstack is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including REST API, and 1 more. Tagged areas include Company, Monitoring, Uptime Monitoring, Cron Job Monitoring, and SSL Monitoring.


  The Pingstack catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Pingstack''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, API reference, engineering blog, and 41 more developer resources.'
plans:
- name: Pingstack Plans Pricing
  plan_count: 4
  slug: pingstack-io-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 4
  name: Pingstack Rate Limits
  slug: pingstack-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Pingstack API Rules
  rule_count: 48
  severity_counts:
    error: 41
    hint: 0
    info: 2
    warn: 5
  slug: pingstack-io-rules
scopes:
- name: Pingstack Scopes
  scope_count: 23
  slug: pingstack-io-scopes
  summary_line: 23 scopes
score:
  band: strong
  composite: 60.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.71
      facet: regulatory
      mean: 15.1
      score: 46.5
      weight: 0.15
    base: 55.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.37
  coverage:
    artifact_dirs: 28
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 36.8
    developer_ergonomics: 64.5
    discoverability: 76.7
    operational_transparency: 71.4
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
    score: 46.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Pingstack Authentication
  slug: pingstack-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Pingstack Domain Security
  slug: pingstack-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Pingstack Vulnerability Disclosure
  slug: pingstack-io-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 3
skills:
- name: monitor-a-scheduled-job
  slug: pingstack-io-monitor-a-scheduled-job
  url: https://artifacts.apis.io/pingstack-io/skills/pingstack-io-monitor-a-scheduled-job.md
- name: publish-a-status-page
  slug: pingstack-io-publish-a-status-page
  url: https://artifacts.apis.io/pingstack-io/skills/pingstack-io-publish-a-status-page.md
- name: respond-to-an-incident
  slug: pingstack-io-respond-to-an-incident
  url: https://artifacts.apis.io/pingstack-io/skills/pingstack-io-respond-to-an-incident.md
slug: pingstack-io
tags:
- Company
- Monitoring
- Uptime Monitoring
- Cron Job Monitoring
- SSL Monitoring
- Status Pages
- Alerting
- Incident Management
- MCP
- DevOps
website: https://pingstack.io/
---
