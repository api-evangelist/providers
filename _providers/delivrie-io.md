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
  - sandbox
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
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 65.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 69
  human_in_the_loop: 0
  name: Delivrie Agentic Access
  operation_count: 117
  slug: delivrie-io-agentic-access
  summary_line: 117 operations · 69 acting
api_count: 1
apis:
- description: 'Official remote MCP server (streamable HTTP) exposing Delivrie sending, inbox, domain, contact, broadcast, template, automation, webhook and reporting tools to AI assistants, authorized by OAuth with '
  name: Delivrie MCP Server
  slug: delivrie-mcp-server
- baseURL: https://delivrie.io/api
  baseurl_source: declared
  description: The AI writing API from Delivrie, for ai writing.
  name: Delivrie AI writing API
  slug: delivrie-io-ai-writing-api
- baseURL: https://delivrie.io/api
  baseurl_source: declared
  description: The API keys API from Delivrie, for api keys.
  name: Delivrie API keys API
  slug: delivrie-io-api-keys-api
- baseURL: https://delivrie.io/api
  baseurl_source: declared
  description: The Automations API from Delivrie, for automations.
  name: Delivrie Automations API
  slug: delivrie-io-automations-api
- baseURL: https://delivrie.io/api
  baseurl_source: declared
  description: The Broadcasts API from Delivrie, for broadcasts.
  name: Delivrie Broadcasts API
  slug: delivrie-io-broadcasts-api
- baseURL: https://delivrie.io/api
  baseurl_source: declared
  description: The Contacts API from Delivrie, for contacts.
  name: Delivrie Contacts API
  slug: delivrie-io-contacts-api
- baseURL: https://delivrie.io/api
  baseurl_source: declared
  description: The Domains API from Delivrie, for domains.
  name: Delivrie Domains API
  slug: delivrie-io-domains-api
- baseURL: https://delivrie.io/api
  baseurl_source: declared
  description: The Emails API from Delivrie, for emails.
  name: Delivrie Emails API
  slug: delivrie-io-emails-api
- baseURL: https://delivrie.io/api
  baseurl_source: declared
  description: The Events API from Delivrie, for events.
  name: Delivrie Events API
  slug: delivrie-io-events-api
- baseURL: https://delivrie.io/api
  baseurl_source: declared
  description: The Inbox API from Delivrie, for inbox.
  name: Delivrie Inbox API
  slug: delivrie-io-inbox-api
- baseURL: https://delivrie.io/api
  baseurl_source: declared
  description: The Metrics & logs API from Delivrie, for metrics & logs.
  name: Delivrie Metrics & logs API
  slug: delivrie-io-metrics-logs-api
- baseURL: https://delivrie.io/api
  baseurl_source: declared
  description: The Pods API from Delivrie, for pods.
  name: Delivrie Pods API
  slug: delivrie-io-pods-api
- baseURL: https://delivrie.io/api
  baseurl_source: declared
  description: The Suppressions API from Delivrie, for suppressions.
  name: Delivrie Suppressions API
  slug: delivrie-io-suppressions-api
- baseURL: https://delivrie.io/api
  baseurl_source: declared
  description: The Templates API from Delivrie, for templates.
  name: Delivrie Templates API
  slug: delivrie-io-templates-api
- baseURL: https://delivrie.io/api
  baseurl_source: declared
  description: The Webhooks API from Delivrie, for webhooks.
  name: Delivrie Webhooks API
  slug: delivrie-io-webhooks-api
- baseURL: https://delivrie.io/api
  baseurl_source: declared
  description: The Subaccounts API from Delivrie, for subaccounts.
  name: Delivrie Subaccounts API
  slug: delivrie-io-subaccounts-api
artifact_total: 43
asyncapis:
- description: ''
  name: Delivrie Io Webhooks
  slug: delivrie-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/delivrie-io/agentic-access/delivrie-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/delivrie-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/delivrie-io/rate-limits/delivrie-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/delivrie-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/delivrie-io/plans/delivrie-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/delivrie-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/delivrie-io/rules/delivrie-io-rules.yml
  title: ''
  type: Spectral
  url: rules/delivrie-io-rules.yml
- group: design
  href: https://artifacts.apis.io/delivrie-io/json-ld/delivrie-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/delivrie-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/delivrie-io/vocabulary/delivrie-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/delivrie-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/delivrie-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/delivrie-io/asyncapi/delivrie-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/delivrie-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/delivrie-io/data-model/delivrie-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/delivrie-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/delivrie-io/cli/delivrie-io-cli.yml
  title: ''
  type: CLI
  url: cli/delivrie-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/delivrie-io/changelog/delivrie-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/delivrie-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/delivrie-io/conventions/delivrie-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/delivrie-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/delivrie-io/conventions/delivrie-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/delivrie-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/delivrie-io/sandbox/delivrie-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/delivrie-io-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://delivrie.io/security
- group: auth
  href: https://artifacts.apis.io/delivrie-io/scopes/delivrie-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/delivrie-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/delivrie-io/lifecycle/delivrie-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/delivrie-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/delivrie-io/errors/delivrie-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/delivrie-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/delivrie-io/conformance/delivrie-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/delivrie-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/delivrie-io/llms/delivrie-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/delivrie-io-llms.txt
- group: build
  href: https://artifacts.apis.io/delivrie-io/mcp/delivrie-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/delivrie-io-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/delivrie-io/well-known/delivrie-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/delivrie-io-security.txt
- group: agent
  href: https://artifacts.apis.io/delivrie-io/well-known/delivrie-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/delivrie-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/delivrie-io/hosts/delivrie-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/delivrie-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/delivrie-io/integrations/delivrie-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/delivrie-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/delivrie-io/vendors/delivrie-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/delivrie-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/delivrie-io/packages/delivrie-io-packages.yml
  title: ''
  type: Packages
  url: packages/delivrie-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/delivrie-io/authentication/delivrie-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/delivrie-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/delivrie-io/security/delivrie-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/delivrie-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/delivrie-io/security/delivrie-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/delivrie-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/delivrie-io/security/delivrie-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/delivrie-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://delivrie.io/
- group: docs
  title: ''
  type: Documentation
  url: https://delivrie.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://delivrie.io/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://delivrie.io/docs/quickstart
- group: operate
  title: ''
  type: Support
  url: https://delivrie.io/support
- group: company
  title: ''
  type: Blog
  url: https://delivrie.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://delivrie.io/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bysurce
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/bysurce/delivrie
- group: commercial
  title: ''
  type: Pricing
  url: https://delivrie.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://delivrie.io/signup
- group: start
  title: ''
  type: Login
  url: https://delivrie.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://delivrie.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://delivrie.io/privacy
- group: auth
  title: ''
  type: Security
  url: https://delivrie.io/security
- group: operate
  title: ''
  type: StatusPage
  url: https://delivrie.io/status
- group: company
  title: ''
  type: Newsroom
  url: https://delivrie.io/brand
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://delivrie.io/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://delivrie.io/security
- group: operate
  title: ''
  type: IncidentNotification
  url: https://delivrie.io/dpa
- group: other
  title: ''
  type: Subprocessors
  url: https://delivrie.io/subprocessors
created: '2026-12-24'
description: Delivrie is an email API for apps and AI agents, built by Surce Inc. It sends transactional email, batch and scheduled sends, broadcasts and automations, and gives agents their own inboxes (instant agents.delivrie.io addresses, pods, scoped keys, IMAP/SMTP and live WebSocket events), with contacts, segments, templates, AI writing, suppressions, metrics and Standard Webhooks events. It ships a REST API with a published OpenAPI 3.1 contract, an SMTP relay, official SDKs for Node.js, Python, Go, Ruby, PHP, Java, .NET and Rust, a CLI, Claude Code skills and a remote OAuth MCP server, with per-key guardrails and human approval for big sends.
image: https://delivrie.io/assets/og-image.jpg?v=7
jsonld:
- class_count: 1
  name: Delivrie Io Context
  property_count: 2
  slug: delivrie-io-context
layout: provider
mcp_servers:
- description: Official remote MCP server (streamable HTTP) for the Delivrie email API. Anonymous POST to the endpoint returns 401 (pre-flight probe); the protected-resource metadata at /.well-known/oauth-protected-
  name: Delivrie MCP server
  slug: delivrie-mcp-server
modified: '2026-12-24'
name: Delivrie
nav: Providers
network: true
overview: 'Delivrie publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including AI writing API, API keys API, Automations API, and 13 more. Tagged areas include Company, Email, Transactional Email, Email Marketing, and AI Agents.


  The Delivrie catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Delivrie''s developer surface includes CLI, changelog, sandbox, authentication, documentation, API reference, getting-started guide, and 45 more developer resources.'
plans:
- name: Delivrie Plans Pricing
  plan_count: 9
  slug: delivrie-io-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 6
  name: Delivrie Rate Limits
  slug: delivrie-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Delivrie API Rules
  rule_count: 57
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 3
  slug: delivrie-io-rules
scopes:
- name: Delivrie Scopes
  scope_count: 3
  slug: delivrie-io-scopes
  summary_line: 3 scopes
score:
  band: exemplar
  composite: 76.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.68
      facet: regulatory
      mean: 15.1
      score: 59.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 70.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 76.04
  coverage:
    artifact_dirs: 29
    catalog_earned: 71.8
    catalog_earned_first_party: 24.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 73.2
    developer_ergonomics: 76.7
    discoverability: 86.7
    operational_transparency: 78.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 15
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 59.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Delivrie Authentication
  slug: delivrie-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Delivrie Domain Security
  slug: delivrie-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Delivrie Vulnerability Disclosure
  slug: delivrie-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Delivrie Trust Center
  slug: delivrie-io-trust-center
  summary_line: GDPR
skill_count: 15
skills:
- name: automations
  slug: delivrie-io-automations
  url: https://artifacts.apis.io/delivrie-io/skills/delivrie-io-automations.md
- name: broadcasts
  slug: delivrie-io-broadcasts
  url: https://artifacts.apis.io/delivrie-io/skills/delivrie-io-broadcasts.md
- name: contacts-sync
  slug: delivrie-io-contacts-sync
  url: https://artifacts.apis.io/delivrie-io/skills/delivrie-io-contacts-sync.md
- name: deliverability-check
  slug: delivrie-io-deliverability-check
  url: https://artifacts.apis.io/delivrie-io/skills/delivrie-io-deliverability-check.md
- name: delivrie-cli
  slug: delivrie-io-delivrie-cli
  url: https://artifacts.apis.io/delivrie-io/skills/delivrie-io-delivrie-cli.md
- name: delivrie
  slug: delivrie-io-delivrie
  url: https://artifacts.apis.io/delivrie-io/skills/delivrie-io-delivrie.md
- name: domain-setup
  slug: delivrie-io-domain-setup
  url: https://artifacts.apis.io/delivrie-io/skills/delivrie-io-domain-setup.md
- name: email-best-practices
  slug: delivrie-io-email-best-practices
  url: https://artifacts.apis.io/delivrie-io/skills/delivrie-io-email-best-practices.md
- name: email-content
  slug: delivrie-io-email-content
  url: https://artifacts.apis.io/delivrie-io/skills/delivrie-io-email-content.md
- name: email-templates
  slug: delivrie-io-email-templates
  url: https://artifacts.apis.io/delivrie-io/skills/delivrie-io-email-templates.md
- name: email-webhooks
  slug: delivrie-io-email-webhooks
  url: https://artifacts.apis.io/delivrie-io/skills/delivrie-io-email-webhooks.md
- name: inbox-triage
  slug: delivrie-io-inbox-triage
  url: https://artifacts.apis.io/delivrie-io/skills/delivrie-io-inbox-triage.md
- name: migrate-from-resend
  slug: delivrie-io-migrate-from-resend
  url: https://artifacts.apis.io/delivrie-io/skills/delivrie-io-migrate-from-resend.md
- name: receive-email
  slug: delivrie-io-receive-email
  url: https://artifacts.apis.io/delivrie-io/skills/delivrie-io-receive-email.md
- name: send-email
  slug: delivrie-io-send-email
  url: https://artifacts.apis.io/delivrie-io/skills/delivrie-io-send-email.md
slug: delivrie-io
tags:
- Company
- Email
- Transactional Email
- Email Marketing
- AI Agents
- MCP
- Inbox
- Webhook
- Developer Tools
- SMTP
website: https://delivrie.io/
---
