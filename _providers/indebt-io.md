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
    mcp_registry_listing: hosted
    mcp_server: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 62.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 1
  name: Indebtio Agentic Access
  operation_count: 22
  slug: indebt-io-agentic-access
  summary_line: 22 operations · 14 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: 'Remote streamable-HTTP MCP server that assistants connect to with OAuth sign-in (passkey or Google). Its tools record debts and payments, list and update debts, schedule reminders, produce a briefing '
  name: Indebtio MCP Server
  slug: indebtio-mcp
- baseURL: https://indebt.io/api/v1
  baseurl_source: declared
  description: The Account API from Indebtio, for account.
  name: Indebtio Account API
  slug: indebt-io-account-api
- baseURL: https://indebt.io/api/v1
  baseurl_source: declared
  description: The Briefing API from Indebtio, for briefing.
  name: Indebtio Briefing API
  slug: indebt-io-briefing-api
- baseURL: https://indebt.io/api/v1
  baseurl_source: declared
  description: The Debts API from Indebtio, for debts.
  name: Indebtio Debts API
  slug: indebt-io-debts-api
- baseURL: https://indebt.io/api/v1
  baseurl_source: declared
  description: The Export API from Indebtio, for export.
  name: Indebtio Export API
  slug: indebt-io-export-api
- baseURL: https://indebt.io/api/v1
  baseurl_source: declared
  description: The Nudges API from Indebtio, for nudges.
  name: Indebtio Nudges API
  slug: indebt-io-nudges-api
- baseURL: https://indebt.io/api/v1
  baseurl_source: declared
  description: The Payments API from Indebtio, for payments.
  name: Indebtio Payments API
  slug: indebt-io-payments-api
- baseURL: https://indebt.io/api/v1
  baseurl_source: declared
  description: The Reminders API from Indebtio, for reminders.
  name: Indebtio Reminders API
  slug: indebt-io-reminders-api
- baseURL: https://indebt.io/api/v1
  baseurl_source: declared
  description: The Webhooks API from Indebtio, for webhooks.
  name: Indebtio Webhooks API
  slug: indebt-io-webhooks-api
artifact_total: 29
asyncapis:
- description: ''
  name: Indebt Io Webhooks
  slug: indebt-io-webhooks
common:
- group: design
  href: https://artifacts.apis.io/indebt-io/asyncapi/indebt-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/indebt-io-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/indebt-io/agentic-access/indebt-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/indebt-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/indebt-io/rate-limits/indebt-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/indebt-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/indebt-io/plans/indebt-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/indebt-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/indebt-io/rules/indebt-io-rules.yml
  title: ''
  type: Spectral
  url: rules/indebt-io-rules.yml
- group: design
  href: https://artifacts.apis.io/indebt-io/json-ld/indebt-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/indebt-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/indebt-io/vocabulary/indebt-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/indebt-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/indebt-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/indebt-io/data-model/indebt-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/indebt-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/indebt-io/cli/indebt-io-cli.yml
  title: ''
  type: CLI
  url: cli/indebt-io-cli.yml
- group: design
  href: https://artifacts.apis.io/indebt-io/conventions/indebt-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/indebt-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/indebt-io/conventions/indebt-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/indebt-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/indebt-io/security/indebt-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/indebt-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/indebt-io/security/indebt-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/indebt-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/indebt-io/scopes/indebt-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/indebt-io-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://indebtio.com/docs/
- group: design
  href: https://artifacts.apis.io/indebt-io/lifecycle/indebt-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/indebt-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/indebt-io/errors/indebt-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/indebt-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/indebt-io/errors/indebt-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/indebt-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/indebt-io/conformance/indebt-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/indebt-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/indebt-io/llms/indebt-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/indebt-io-llms.txt
- group: build
  href: https://artifacts.apis.io/indebt-io/mcp/indebt-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/indebt-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/indebt-io/mcp/indebt-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/indebt-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/indebt-io/well-known/indebt-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/indebt-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/indebt-io/hosts/indebt-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/indebt-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/indebt-io/integrations/indebt-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/indebt-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/indebt-io/vendors/indebt-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/indebt-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/indebt-io/packages/indebt-io-packages.yml
  title: ''
  type: SDKs
  url: packages/indebt-io-packages.yml
- group: build
  href: https://artifacts.apis.io/indebt-io/packages/indebt-io-packages.yml
  title: ''
  type: Packages
  url: packages/indebt-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/indebt-io/authentication/indebt-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/indebt-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://indebt.io/
- group: auth
  href: https://artifacts.apis.io/indebt-io/security/indebt-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/indebt-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://indebtio.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://indebtio.com/docs/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://indebtio.com/guide/
- group: operate
  title: ''
  type: Support
  url: https://indebtio.com/support/
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/indebtio/indebtio
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/indebtio
- group: start
  title: ''
  type: Login
  url: https://indebt.io/account
- group: commercial
  title: ''
  type: TermsOfService
  url: https://indebtio.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://indebtio.com/privacy/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://indebtio.com/privacy/
- group: other
  title: ''
  type: DataResidency
  url: https://indebtio.com/privacy/
- group: other
  title: ''
  type: Subprocessors
  url: https://indebtio.com/privacy/
created: '2026-12-25'
description: 'Indebtio is a free, open-source (AGPL-3.0) IOU tracker that lives inside AI assistants such as Claude, ChatGPT and Cursor over a remote MCP server. It records money lent between people who know each other, reminds the user when to ask for it, and gives the other person a page where they can confirm the debt, report a payment, suggest a plan or dispute it. It also publishes a REST API with webhooks, a TypeScript SDK and a command line tool. Indebtio is not a debt collector: it never contacts the other person, handles money or gives legal advice.'
image: https://indebtio.com/apple-touch-icon.png
json_schemas:
- name: briefing
  property_count: 14
  slug: indebt-io-briefing
- name: debtCreated
  property_count: 2
  slug: indebt-io-debt-created
- name: debtDeleted
  property_count: 1
  slug: indebt-io-debt-deleted
- name: debtDetail
  property_count: 21
  slug: indebt-io-debt-detail
- name: debts
  property_count: 2
  slug: indebt-io-debts
- name: payment
  property_count: 2
  slug: indebt-io-payment
jsonld:
- class_count: 15
  name: Indebt Io Context
  property_count: 48
  slug: indebt-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at indebt.io over streamable HTTP requiring OAuth; 19 tools listed.
  name: Indebtio MCP Server
  slug: io-github-indebtio-indebtio
modified: '2026-12-25'
name: Indebtio
nav: Providers
network: true
overview: 'Indebtio publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Account API, Briefing API, Debts API, and 6 more. Tagged areas include Company, Personal Finance, IOU, Debt Tracking, and Reminders.


  The Indebtio catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Indebtio''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, support, and 38 more developer resources.'
plans:
- name: Indebtio Plans Pricing
  plan_count: 1
  slug: indebt-io-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 1
  name: Indebtio Rate Limits
  slug: indebt-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Indebtio API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: indebt-io-rules
scopes:
- name: Indebtio Scopes
  scope_count: 3
  slug: indebt-io-scopes
  summary_line: 3 scopes
score:
  band: strong
  composite: 60.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.43
      facet: regulatory
      mean: 15.1
      score: 51.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.33
  coverage:
    artifact_dirs: 28
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 71.6
    developer_ergonomics: 62.2
    discoverability: 75.0
    operational_transparency: 47.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 51.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Indebtio Authentication
  slug: indebt-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Indebtio Domain Security
  slug: indebt-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Indebtio Vulnerability Disclosure
  slug: indebt-io-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 3
skills:
- name: record-and-confirm-payments
  slug: indebt-io-payments
  url: https://artifacts.apis.io/indebt-io/skills/indebt-io-payments.md
- name: record-debt-and-share
  slug: indebt-io-record-debt-and-share
  url: https://artifacts.apis.io/indebt-io/skills/indebt-io-record-debt-and-share.md
- name: schedule-reminders
  slug: indebt-io-reminders
  url: https://artifacts.apis.io/indebt-io/skills/indebt-io-reminders.md
slug: indebt-io
tags:
- Company
- Personal Finance
- IOU
- Debt Tracking
- Reminders
- MCP
- Open Source
- Webhook
website: https://indebt.io/
---
