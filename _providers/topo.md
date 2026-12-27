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
  - scopes
  - rate-limits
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
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 60.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 69
  human_in_the_loop: 1
  name: Topo Agentic Access
  operation_count: 120
  slug: topo-agentic-access
  summary_line: 120 operations · 69 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Remote MCP server (streamable HTTP) that lets Claude and other MCP clients triage replies, clear tasks, review leads, run sequences, source leads and manage exclusions in a Topo workspace. OAuth 2.0 w
  name: Topo MCP Connector
  slug: topo-mcp-connector
- baseURL: https://api.topo.io
  baseurl_source: declared
  description: Manage account lists, list entries, and account-level exclusions.
  name: Topo Accounts API
  slug: topo-accounts-api
- baseURL: https://api.topo.io
  baseurl_source: declared
  description: Read the immutable event log produced by outbound sequences (sent, opened, replied, meeting booked, etc.).
  name: Topo Activities API
  slug: topo-activities-api
- baseURL: https://api.topo.io
  baseurl_source: declared
  description: Log calls made to contacts outside Topo, with their outcome.
  name: Topo Calls API
  slug: topo-calls-api
- baseURL: https://api.topo.io
  baseurl_source: declared
  description: Manage contact lists, list entries, and contact-level exclusions.
  name: Topo Contacts API
  slug: topo-contacts-api
- baseURL: https://api.topo.io
  baseurl_source: declared
  description: 'Ingest first-party events (product usage, website activity, form submissions) and read them back to verify ingestion and resolution. Every well-formed event is accepted (HTTP 202) and stored. Subject '
  name: Topo Events API
  slug: topo-events-api
- baseURL: https://api.topo.io
  baseurl_source: declared
  description: 'Identity of the API key in use: the workspace it belongs to and its scopes.'
  name: Topo Me API
  slug: topo-me-api
- baseURL: https://api.topo.io
  baseurl_source: declared
  description: Read email and LinkedIn messages exchanged in outreach sequences.
  name: Topo Messages API
  slug: topo-messages-api
- baseURL: https://api.topo.io
  baseurl_source: declared
  description: The playbooks API from Topo, for playbooks.
  name: Topo Playbooks API
  slug: topo-playbooks-api
- baseURL: https://api.topo.io
  baseurl_source: declared
  description: Find records by name across kinds and load any match back. A search result carries a typed id (`<type>:<uuid>`) that `GET /v1/fetch` resolves into the full record, so a name is enough to reach a lead,
  name: Topo Search API
  slug: topo-search-api
- baseURL: https://api.topo.io
  baseurl_source: declared
  description: Manage reusable sequence templates that seed new sequences.
  name: Topo Sequence Templates API
  slug: topo-sequence-templates-api
- baseURL: https://api.topo.io
  baseurl_source: declared
  description: Manage outbound sequences and inspect their execution state.
  name: Topo Sequences API
  slug: topo-sequences-api
- baseURL: https://api.topo.io
  baseurl_source: declared
  description: 'Create and run buying signals: a signal watches one catalog preset (hiring, funding, technology adoption, news, LinkedIn activity, or your own first-party events), checks it daily, and imports the qua'
  name: Topo Signals API
  slug: topo-signals-api
- baseURL: https://api.topo.io
  baseurl_source: declared
  description: List and inspect tasks in the workspace.
  name: Topo Tasks API
  slug: topo-tasks-api
- baseURL: https://api.topo.io
  baseurl_source: declared
  description: The threads API from Topo, for threads.
  name: Topo Threads API
  slug: topo-threads-api
- baseURL: https://api.topo.io
  baseurl_source: declared
  description: List users in the authenticated organization.
  name: Topo Users API
  slug: topo-users-api
- baseURL: https://api.topo.io
  baseurl_source: declared
  description: Manage webhook subscriptions to receive outbound event notifications.
  name: Topo Webhooks API
  slug: topo-webhooks-api
artifact_total: 39
asyncapis:
- description: ''
  name: Topo Webhooks
  slug: topo-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/topo/agentic-access/topo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/topo-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/topo/rate-limits/topo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/topo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/topo/plans/topo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/topo-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/topo/rules/topo-rules.yml
  title: ''
  type: Spectral
  url: rules/topo-rules.yml
- group: design
  href: https://artifacts.apis.io/topo/json-ld/topo-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/topo-context.jsonld
- group: design
  href: https://artifacts.apis.io/topo/vocabulary/topo-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/topo-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/topo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/topo/asyncapi/topo-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/topo-webhooks.yml
- group: design
  href: https://artifacts.apis.io/topo/data-model/topo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/topo-data-model.yml
- group: operate
  href: https://artifacts.apis.io/topo/changelog/topo-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/topo-changelog.yml
- group: design
  href: https://artifacts.apis.io/topo/conventions/topo-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/topo-conventions.yml
- group: design
  href: https://artifacts.apis.io/topo/conventions/topo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/topo-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.topo.io/
- group: auth
  href: https://artifacts.apis.io/topo/scopes/topo-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/topo-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.topo.io/api-reference/introduction
- group: design
  href: https://artifacts.apis.io/topo/lifecycle/topo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/topo-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/topo/errors/topo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/topo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/topo/conformance/topo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/topo-conformance.yml
- group: agent
  href: https://artifacts.apis.io/topo/llms/topo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/topo-llms.txt
- group: other
  href: https://artifacts.apis.io/topo/a2a/topo-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/topo-a2a.yml
- group: build
  href: https://artifacts.apis.io/topo/mcp/topo-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/topo-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/topo/mcp/topo-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/topo-mcp.yml
- group: auth
  href: https://artifacts.apis.io/topo/well-known/topo-topo-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/topo-topo-security.txt
- group: auth
  href: https://artifacts.apis.io/topo/well-known/topo-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/topo-security.txt
- group: agent
  href: https://artifacts.apis.io/topo/well-known/topo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/topo-well-known.yml
- group: other
  href: https://artifacts.apis.io/topo/hosts/topo-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/topo-hosts.yml
- group: build
  href: https://artifacts.apis.io/topo/integrations/topo-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/topo-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/topo/vendors/topo-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/topo-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://support.topo.io/articles/7352999357-your-onboarding-with-topo
- group: auth
  href: https://artifacts.apis.io/topo/authentication/topo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/topo-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.topo.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.topo.io/api-reference/introduction
- group: docs
  title: ''
  type: Documentation
  url: https://docs.topo.io/api-reference/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.topo.io/api-reference/signals
- group: company
  title: ''
  type: Blog
  url: https://www.topo.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.topo.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://support.topo.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.topo.io/consents/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.topo.io/consents/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://www.topo.io/security
- group: operate
  title: ''
  type: StatusPage
  url: https://status.topo.io/
- group: operate
  title: ''
  type: ChangeLog
  url: https://support.topo.io/articles/8255966632-release-notes?lang=en
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/topo-sales
- group: start
  title: ''
  type: Login
  url: https://agent.topo.io/
- group: auth
  href: https://artifacts.apis.io/topo/security/topo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/topo-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/topo/security/topo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/topo-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/topo/security/topo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/topo-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.topo.io/consents/privacy-policy
created: '2026-12-24'
description: 'Topo is a Paris-founded, Y Combinator-backed AI sales platform that automates outbound prospecting: buying-signal monitoring, a B2B contact and company database with enrichment, multichannel email and LinkedIn sequences, a sales task workspace and an AI outbound agent. Developers integrate through the Topo Public API at api.topo.io, a REST API authenticated with scoped bearer API keys, signed webhooks for outreach engagement events, and a remote MCP connector at mcp.topo.io that lets Claude and other MCP clients work in a Topo workspace over OAuth.'
image: https://www.topo.io/media/8vl3FJrbdd4dwZ7sOio7hMieU.jpg
json_schemas:
- name: ActivityPublicOutput
  property_count: 3
  slug: topo-activity-public-output
- name: CreateSignalPublicInput
  property_count: 13
  slug: topo-create-signal-public-input
- name: GetAndEnrichContactPublicOutput
  property_count: 18
  slug: topo-get-and-enrich-contact-public-output
- name: SignalDetailPublicOutput
  property_count: 23
  slug: topo-signal-detail-public-output
- name: SignalPublicOutput
  property_count: 18
  slug: topo-signal-public-output
- name: TaskPublicOutput
  property_count: 20
  slug: topo-task-public-output
jsonld:
- class_count: 120
  name: Topo Context
  property_count: 190
  slug: topo-context
layout: provider
mcp_servers:
- description: Official remote MCP server for a Topo workspace (streamable HTTP). The server URL, OAuth scopes and the tool list below are as published on the provider documentation page; the live tools/list is behi
  name: Topo MCP connector
  slug: topo-mcp-connector
modified: '2026-12-24'
name: Topo
nav: Providers
network: true
overview: 'Topo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Accounts API, Activities API, Calls API, and 14 more. Tagged areas include Company, Sales, Sales Automation, Outbound, and Prospecting.


  The Topo catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Topo''s developer surface includes changelog, getting-started guide, authentication, documentation, API reference, engineering blog, pricing, and 41 more developer resources.'
plans:
- name: Topo Plans Pricing
  plan_count: 2
  slug: topo-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 3
  name: Topo Rate Limits
  slug: topo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Topo API Rules
  rule_count: 58
  severity_counts:
    error: 48
    hint: 0
    info: 2
    warn: 8
  slug: topo-rules
scopes:
- name: Topo Scopes
  scope_count: 29
  slug: topo-scopes
  summary_line: 29 scopes
score:
  band: exemplar
  composite: 73.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.18
      facet: regulatory
      mean: 15.1
      score: 49.6
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 65.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.76
  coverage:
    artifact_dirs: 29
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 78.3
    developer_ergonomics: 57.6
    discoverability: 85.0
    operational_transparency: 81.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 16
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 49.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 33.3
security:
- kind: authentication
  name: Topo Authentication
  slug: topo-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Topo Domain Security
  slug: topo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Topo Vulnerability Disclosure
  slug: topo-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Topo Trust Center
  slug: topo-trust-center
  summary_line: SOC 2, GDPR
skill_count: 4
skills:
- name: topo-enroll-and-control-sequences
  slug: topo-enroll-and-control-sequences
  url: https://artifacts.apis.io/topo/skills/topo-enroll-and-control-sequences.md
- name: topo-subscribe-to-webhooks
  slug: topo-subscribe-to-webhooks
  url: https://artifacts.apis.io/topo/skills/topo-subscribe-to-webhooks.md
- name: topo-sync-and-enrich-contacts
  slug: topo-sync-and-enrich-contacts
  url: https://artifacts.apis.io/topo/skills/topo-sync-and-enrich-contacts.md
- name: topo-triage-replies
  slug: topo-triage-replies
  url: https://artifacts.apis.io/topo/skills/topo-triage-replies.md
slug: topo
tags:
- Company
- Sales
- Sales Automation
- Outbound
- Prospecting
- Lead Generation
- Sales Engagement
- AI Agents
- MCP
- Webhook
website: https://www.topo.io/
---
