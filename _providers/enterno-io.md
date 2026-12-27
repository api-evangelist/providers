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
  band: agent-native
  dimensions:
    agent_card: near-conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 46
  human_in_the_loop: 1
  name: Enterno.io Agentic Access
  operation_count: 112
  slug: enterno-io-agentic-access
  summary_line: 112 operations · 46 acting · 1 human-in-the-loop
api_count: 2
apis:
- description: Hosted Model Context Protocol server (streamable HTTP) exposing Enterno.io site-diagnostics tools and account management for monitors, maintenance windows, incidents and AI visibility. Authenticated w
  name: Enterno MCP Server
  slug: enterno-mcp-server
- baseURL: https://enterno.io/api/v4
  baseurl_source: declared
  description: Workspace plan capabilities, allowed regions per check type, quotas, and API key scopes.
  name: Enterno.io Account API
  slug: enterno-io-account-api
- baseURL: https://enterno.io/api/v2
  baseurl_source: declared
  description: AI crawler readiness, llms.txt, OpenAPI checks
  name: Enterno.io AI Readiness API
  slug: enterno-io-ai-readiness-api
- baseURL: https://enterno.io/api/v4
  baseurl_source: declared
  description: The ai-visibility API from Enterno.io, for ai-visibility.
  name: Enterno.io AI Visibility API
  slug: enterno-io-ai-visibility-api
- baseURL: https://enterno.io/api/v4
  baseurl_source: declared
  description: Signed audit export (compliance).
  name: Enterno.io Audit API
  slug: enterno-io-audit-api
- baseURL: https://enterno.io/api/v4
  baseurl_source: declared
  description: Submit and poll batch URL checks for multiple domains at once.
  name: Enterno.io Batch API
  slug: enterno-io-batch-api
- baseURL: https://enterno.io/api/v4
  baseurl_source: declared
  description: HTTP header checking
  name: Enterno.io Check API
  slug: enterno-io-check-api
- baseURL: https://enterno.io/api/v4
  baseurl_source: declared
  description: The Client Spaces API from Enterno.io, for client spaces.
  name: Enterno.io Client Spaces API
  slug: enterno-io-client-spaces-api
- baseURL: https://enterno.io/api/v2
  baseurl_source: declared
  description: HTTP, DNS, SSL, ping, and IP checks
  name: Enterno.io Core Tools API
  slug: enterno-io-core-tools-api
- baseURL: https://enterno.io/api/v4
  baseurl_source: declared
  description: DNS record lookups
  name: Enterno.io DNS API
  slug: enterno-io-dns-api
- baseURL: https://enterno.io/api/v4
  baseurl_source: declared
  description: Webhook delivery history and diagnostics.
  name: Enterno.io Events API
  slug: enterno-io-events-api
- baseURL: https://enterno.io/api/v4
  baseurl_source: declared
  description: Website health scoring
  name: Enterno.io Health API
  slug: enterno-io-health-api
- baseURL: https://enterno.io/api/v4
  baseurl_source: declared
  description: Incident listing, detail chronology, manual creation, acknowledgement, resolution, and updates.
  name: Enterno.io Incidents API
  slug: enterno-io-incidents-api
- baseURL: https://enterno.io/api/v4
  baseurl_source: declared
  description: IP geolocation
  name: Enterno.io IP API
  slug: enterno-io-ip-api
- baseURL: https://enterno.io/api/v4
  baseurl_source: declared
  description: Scheduled and immediate maintenance windows (CRUD, DST-aware recurrence, group scope preview, CI/CD idempotent start/stop).
  name: Enterno.io Maintenance API
  slug: enterno-io-maintenance-api
- baseURL: https://enterno.io/api/v2
  baseurl_source: declared
  description: Uptime monitoring endpoints (v2+)
  name: Enterno.io Monitoring API
  slug: enterno-io-monitoring-api
- baseURL: https://enterno.io/api/v4
  baseurl_source: declared
  description: Uptime monitoring CRUD
  name: Enterno.io Monitors API
  slug: enterno-io-monitors-api
- baseURL: https://enterno.io/api/v4
  baseurl_source: declared
  description: Ping, port check, traceroute
  name: Enterno.io Ping API
  slug: enterno-io-ping-api
- baseURL: https://enterno.io/api/v2
  baseurl_source: declared
  description: Security and reputation checks (spam, abuse, RKN)
  name: Enterno.io Security API
  slug: enterno-io-security-api
- baseURL: https://enterno.io/api/v2
  baseurl_source: declared
  description: CMS detection, DNS propagation, WHOIS, broken links
  name: Enterno.io SEO & Discovery API
  slug: enterno-io-seo-discovery-api
- baseURL: https://enterno.io/api/v4
  baseurl_source: declared
  description: CI verdict, immediate checks, and deployment markers for SEO & Release Guard.
  name: Enterno.io SEO Guard API
  slug: enterno-io-seo-guard-api
- baseURL: https://enterno.io/api/v4
  baseurl_source: declared
  description: SSL/TLS certificate checks
  name: Enterno.io SSL API
  slug: enterno-io-ssl-api
- baseURL: https://enterno.io/api/v4
  baseurl_source: declared
  description: Public status pages
  name: Enterno.io Status API
  slug: enterno-io-status-api
- baseURL: https://enterno.io/api/v4
  baseurl_source: declared
  description: The Tools API from Enterno.io, for tools.
  name: Enterno.io Tools API
  slug: enterno-io-tools-api
- baseURL: https://enterno.io/api/v4
  baseurl_source: declared
  description: Manage webhook subscriptions for event notifications.
  name: Enterno.io Webhooks API
  slug: enterno-io-webhooks-api
artifact_total: 46
asyncapis:
- description: ''
  name: Enterno Io Webhooks
  slug: enterno-io-webhooks
common:
- group: design
  href: https://artifacts.apis.io/enterno-io/asyncapi/enterno-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/enterno-io-webhooks.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://enterno.io/en/health
- group: agent
  href: https://artifacts.apis.io/enterno-io/agentic-access/enterno-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/enterno-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/enterno-io/rate-limits/enterno-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/enterno-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/enterno-io/plans/enterno-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/enterno-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/enterno-io/rules/enterno-io-rules.yml
  title: ''
  type: Spectral
  url: rules/enterno-io-rules.yml
- group: design
  href: https://artifacts.apis.io/enterno-io/json-ld/enterno-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/enterno-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/enterno-io/vocabulary/enterno-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/enterno-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/enterno-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/enterno-io/data-model/enterno-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/enterno-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/enterno-io/changelog/enterno-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/enterno-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/enterno-io/conventions/enterno-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/enterno-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/enterno-io/conventions/enterno-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/enterno-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/enterno-io/scopes/enterno-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/enterno-io-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://enterno.io/en/api-docs
- group: design
  href: https://artifacts.apis.io/enterno-io/lifecycle/enterno-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/enterno-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/enterno-io/errors/enterno-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/enterno-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/enterno-io/conformance/enterno-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/enterno-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/enterno-io/llms/enterno-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/enterno-io-llms.txt
- group: other
  href: https://artifacts.apis.io/enterno-io/a2a/enterno-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/enterno-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/enterno-io/mcp/enterno-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/enterno-io-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/enterno-io/well-known/enterno-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/enterno-io-security.txt
- group: agent
  href: https://artifacts.apis.io/enterno-io/well-known/enterno-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/enterno-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/enterno-io/hosts/enterno-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/enterno-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/enterno-io/integrations/enterno-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/enterno-io-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/enterno-io/packages/enterno-io-packages.yml
  title: ''
  type: SDKs
  url: packages/enterno-io-packages.yml
- group: build
  href: https://artifacts.apis.io/enterno-io/packages/enterno-io-packages.yml
  title: ''
  type: Packages
  url: packages/enterno-io-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://enterno.io/security
- group: auth
  href: https://artifacts.apis.io/enterno-io/authentication/enterno-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/enterno-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/enterno-io/security/enterno-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/enterno-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/enterno-io/security/enterno-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/enterno-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://enterno.io/
- group: docs
  title: ''
  type: Documentation
  url: https://enterno.io/en/api-docs
- group: docs
  title: ''
  type: APIReference
  url: https://enterno.io/en/api-docs
- group: commercial
  title: ''
  type: Pricing
  url: https://enterno.io/en/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://enterno.io/en/changelog
- group: operate
  title: ''
  type: Support
  url: https://enterno.io/en/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://enterno.io/en/privacy
- group: start
  title: ''
  type: SignUp
  url: https://enterno.io/en/register
- group: start
  title: ''
  type: Login
  url: https://enterno.io/en/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/enterno-io
- group: operate
  title: ''
  type: StatusPage
  url: https://enterno.io/en/status/enterno
- group: design
  title: ''
  type: Webhooks
  url: https://enterno.io/integrations/webhooks
- group: build
  title: ''
  type: Integrations
  url: https://enterno.io/en/integrations
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://enterno.io/en/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://enterno.io/en/privacy
created: '2026-12-24'
description: 'Enterno.io is a website monitoring and diagnostics platform: uptime, SSL, DNS, ping and heartbeat monitors with public status pages, plus on-demand checks for HTTP headers, security headers, redirects, WHOIS, email deliverability, PageSpeed, SEO and AI-readiness. It exposes these through a keyed REST API (v4), a keyless open API, a hosted MCP server (published to the MCP registry as Enterno.io Site Diagnostics) and an A2A agent card, with signed webhooks for monitor and certificate events.'
image: https://enterno.io/assets/images/og-default.png
json_schemas:
- name: AccountCapabilities
  property_count: 7
  slug: enterno-io-account-capabilities
- name: AlertRoutingRuleInput
  property_count: 16
  slug: enterno-io-alert-routing-rule-input
- name: AlertRoutingRule
  property_count: 20
  slug: enterno-io-alert-routing-rule
- name: HealthResult
  property_count: 9
  slug: enterno-io-health-result
- name: MaintenanceWindow
  property_count: 24
  slug: enterno-io-maintenance-window
- name: Monitor
  property_count: 48
  slug: enterno-io-monitor
jsonld:
- class_count: 39
  name: Enterno Io Context
  property_count: 243
  slug: enterno-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at enterno.io requiring an API key; 70 tools listed.
  name: Enterno MCP Server
  slug: enterno-mcp-server
modified: '2026-12-25'
name: Enterno.io
nav: Providers
network: true
overview: 'Enterno.io publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Account API, AI Readiness API, AI Visibility API, and 22 more. Tagged areas include Company, Website Monitoring, Uptime Monitoring, Diagnostics, and DNS.


  The Enterno.io catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Enterno.io''s developer surface includes getting-started guide, changelog, authentication, documentation, API reference, pricing, support, and 39 more developer resources.'
plans:
- name: Enterno.io Plans Pricing
  plan_count: 6
  slug: enterno-io-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 14
  name: Enterno.io Rate Limits
  slug: enterno-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Enterno.io API Rules
  rule_count: 62
  severity_counts:
    error: 47
    hint: 0
    info: 3
    warn: 12
  slug: enterno-io-rules
scopes:
- name: Enterno.io Scopes
  scope_count: 9
  slug: enterno-io-scopes
  summary_line: 9 scopes
score:
  band: exemplar
  composite: 68.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.32
      facet: regulatory
      mean: 15.1
      score: 43.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.11
  coverage:
    artifact_dirs: 29
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 83.8
    developer_ergonomics: 58.1
    discoverability: 75.0
    operational_transparency: 85.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 24
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 43.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Enterno.io Authentication
  slug: enterno-io-authentication
  summary_line: apiKey · 5 schemes
- kind: domain-security
  name: Enterno.io Domain Security
  slug: enterno-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Enterno.io Vulnerability Disclosure
  slug: enterno-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: enterno-io-maintenance-window
  slug: enterno-io-maintenance-window
  url: https://artifacts.apis.io/enterno-io/skills/enterno-io-maintenance-window.md
- name: enterno-io-uptime-monitor-setup
  slug: enterno-io-uptime-monitor-setup
  url: https://artifacts.apis.io/enterno-io/skills/enterno-io-uptime-monitor-setup.md
- name: enterno-io-webhook-subscription
  slug: enterno-io-webhook-subscription
  url: https://artifacts.apis.io/enterno-io/skills/enterno-io-webhook-subscription.md
- name: enterno-website-diagnostics
  slug: enterno-io-website-diagnostics
  url: https://artifacts.apis.io/enterno-io/skills/enterno-io-website-diagnostics.md
slug: enterno-io
tags:
- Company
- Website Monitoring
- Uptime Monitoring
- Diagnostics
- DNS
- SSL
- Security Headers
- Status Pages
- MCP
- SEO
website: https://enterno.io/
---
