---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://cykanner.io/api/v1
  baseurl_source: declared
  description: Programmatic access to an organization's monitored emails, breach scans, breach findings, account activity and alert channel configuration. JSON over HTTPS under /api/v1, authenticated with an organiz
  name: Cykanner Breach Monitoring API
  slug: cykanner-breach-monitoring-api
- description: 'Remote Model Context Protocol server (Streamable HTTP, stateless, single POST endpoint) that gives AI assistants such as Claude, Cursor, VS Code and Codex the same data as the REST API, authenticated '
  name: Cykanner MCP Server
  slug: cykanner-mcp-server
artifact_total: 19
asyncapis:
- description: ''
  name: Cykanner Io Webhooks
  slug: cykanner-io-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/cykanner-io/rate-limits/cykanner-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cykanner-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cykanner-io/plans/cykanner-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cykanner-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cykanner-io/rules/cykanner-io-rules.yml
  title: ''
  type: Spectral
  url: rules/cykanner-io-rules.yml
- group: design
  href: https://artifacts.apis.io/cykanner-io/json-ld/cykanner-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cykanner-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/cykanner-io/vocabulary/cykanner-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cykanner-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cykanner-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cykanner-io/asyncapi/cykanner-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cykanner-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/cykanner-io/data-model/cykanner-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cykanner-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/cykanner-io/conventions/cykanner-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cykanner-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/cykanner-io/authentication/cykanner-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cykanner-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/cykanner-io/lifecycle/cykanner-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cykanner-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cykanner-io/errors/cykanner-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/cykanner-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/cykanner-io/conformance/cykanner-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cykanner-io-conformance.yml
- group: build
  href: https://artifacts.apis.io/cykanner-io/mcp/cykanner-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/cykanner-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cykanner-io/mcp/cykanner-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cykanner-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/cykanner-io/well-known/cykanner-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cykanner-io-security.txt
- group: agent
  href: https://artifacts.apis.io/cykanner-io/well-known/cykanner-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cykanner-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/cykanner-io/hosts/cykanner-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/cykanner-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/cykanner-io/integrations/cykanner-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/cykanner-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cykanner-io/vendors/cykanner-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/cykanner-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cykanner-io/security/cykanner-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cykanner-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cykanner-io/security/cykanner-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cykanner-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cykanner.io/
- group: docs
  title: ''
  type: Documentation
  url: https://cykanner.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://cykanner.io/docs/api
- group: company
  title: ''
  type: Blog
  url: https://cykanner.io/blog
- group: start
  title: ''
  type: Login
  url: https://cykanner.io/auth/login
- group: start
  title: ''
  type: SignUp
  url: https://cykanner.io/auth/login?signup=true
- group: commercial
  title: ''
  type: Pricing
  url: https://cykanner.io/#pricing
- group: operate
  title: ''
  type: Support
  url: https://cykanner.io/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cykanner.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cykanner.io/privacy
- group: auth
  title: ''
  type: Security
  url: https://cykanner.io/security
- group: design
  title: ''
  type: Webhooks
  url: https://cykanner.io/docs/webhooks
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://cykanner.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://cykanner.io/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://cykanner.io/dpa
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://cykanner.io/mcp
  - status: 200
    url: https://cykanner.io/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: Cykanner is a data breach monitoring service that tells organizations when their team's work email addresses appear in known breaches. It runs scheduled scans (daily by default) and on-demand scans over verified company domains, tracks and resolves breach findings, and alerts through email, Slack, Microsoft Teams, Jira or signed webhooks. It exposes a bearer-key REST API under /api/v1, signed webhooks, and a remote Streamable HTTP MCP server so AI assistants can manage monitored emails, scans, findings and alert channels.
image: https://cykanner.io/og-image.png
json_schemas:
- name: GetApiV1BreachesResponse
  property_count: 3
  slug: cykanner-io-get-api-v1-breaches-response
- name: PatchApiV1AlertConfigsIdRequest
  property_count: 8
  slug: cykanner-io-patch-api-v1-alert-configs-id-request
- name: PostApiV1AlertConfigsRequest
  property_count: 6
  slug: cykanner-io-post-api-v1-alert-configs-request
- name: PostApiV1BreachesAcknowledgeBulkRequest
  property_count: 4
  slug: cykanner-io-post-api-v1-breaches-acknowledge-bulk-request
- name: PostApiV1BreachesAcknowledgeRequest
  property_count: 3
  slug: cykanner-io-post-api-v1-breaches-acknowledge-request
- name: PostApiV1EmailsRequest
  property_count: 4
  slug: cykanner-io-post-api-v1-emails-request
jsonld:
- class_count: 39
  name: Cykanner Io Context
  property_count: 43
  slug: cykanner-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at cykanner.io over streamable HTTP requiring an API key; 18 tools listed.
  name: Cykanner MCP server
  slug: cykanner-mcp-server
modified: '2026-12-24'
name: Cykanner
nav: Providers
network: true
overview: 'Cykanner is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Breach Monitoring API, and 1 more. Tagged areas include Company, Data Breach Monitoring, Security, Credential Exposure, and Email Monitoring.


  The Cykanner catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Cykanner''s developer surface includes authentication, documentation, API reference, engineering blog, signup flow, pricing, support, and 30 more developer resources.'
plans:
- name: Cykanner Plans Pricing
  plan_count: 3
  slug: cykanner-io-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 11
  name: Cykanner Rate Limits
  slug: cykanner-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Cykanner API Rules
  rule_count: 46
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 1
  slug: cykanner-io-rules
score:
  band: developing
  composite: 48.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.03
      facet: regulatory
      mean: 15.1
      score: 42.0
      weight: 0.15
    base: 44.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.59
  coverage:
    artifact_dirs: 23
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 36.6
    discoverability: 78.3
    operational_transparency: 45.2
  provenance:
    conformance: derived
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
    score: 42.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Cykanner Authentication
  slug: cykanner-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Cykanner Domain Security
  slug: cykanner-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Cykanner Vulnerability Disclosure
  slug: cykanner-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: onboard-monitored-emails
  slug: cykanner-io-onboard-monitored-emails
  url: https://artifacts.apis.io/cykanner-io/skills/cykanner-io-onboard-monitored-emails.md
- name: triage-breach-findings
  slug: cykanner-io-triage-breach-findings
  url: https://artifacts.apis.io/cykanner-io/skills/cykanner-io-triage-breach-findings.md
slug: cykanner-io
tags:
- Company
- Data Breach Monitoring
- Security
- Credential Exposure
- Email Monitoring
- MCP
- Webhook
- Cybersecurity
website: https://cykanner.io/
---
