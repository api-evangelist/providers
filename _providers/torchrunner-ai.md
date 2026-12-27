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
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 250
  human_in_the_loop: 6
  name: Torchrunner Agentic Access
  operation_count: 372
  slug: torchrunner-ai-agentic-access
  summary_line: 372 operations · 250 acting · 6 human-in-the-loop
api_count: 3
apis:
- description: Remote Model Context Protocol server over streamable HTTP that lets AI assistants read and work a Torchrunner workspace under the connecting seat's rights, with OAuth 2.1 sign-in and dynamic client re
  name: Torchrunner MCP Server
  slug: torchrunner-mcp-server
- description: 'Remote streamable HTTP MCP server for runnerID that gives agents tools to fill logins and codes, manage vault items, sessions and approvals, and hand off steps, plus a directory-safe endpoint used by '
  name: runnerID MCP Server
  slug: runnerid-mcp-server
- baseURL: https://torchrunner.ai
  baseurl_source: declared
  description: Public, unauthenticated endpoints on torchrunner.ai that serve Torchrunner's tool-comparison dataset as markdown, JSON and CSV, including stack comparisons, job-area answers and rival-by-rival compari
  name: Torchrunner Comparison Data API
  slug: torchrunner-comparison-api
- baseURL: https://app.torchrunner.ai
  baseurl_source: declared
  description: The Agreements API from Torchrunner, for agreements.
  name: Torchrunner Agreements API
  slug: torchrunner-ai-agreements-api
- baseURL: https://api.runnerid.torchrunner.ai
  baseurl_source: declared
  description: Owner decisions and approval status.
  name: Torchrunner Approvals API
  slug: torchrunner-ai-approvals-api
- baseURL: https://app.torchrunner.ai
  baseurl_source: declared
  description: The Booking API from Torchrunner, for booking.
  name: Torchrunner Booking API
  slug: torchrunner-ai-booking-api
- baseURL: https://api.runnerid.torchrunner.ai
  baseurl_source: declared
  description: The owner's paired Chrome browsers and sign-ins typed there by the runnerID extension. Bearer API key.
  name: Torchrunner Browsers API
  slug: torchrunner-ai-browsers-api
- baseURL: https://api.runnerid.torchrunner.ai
  baseurl_source: declared
  description: The Claim API from Torchrunner, for claim.
  name: Torchrunner Claim API
  slug: torchrunner-ai-claim-api
- baseURL: https://app.torchrunner.ai/api/v1
  baseurl_source: declared
  description: The Compare Text API from Torchrunner, for compare text.
  name: Torchrunner Compare Text API
  slug: torchrunner-ai-compare-text-api
- baseURL: https://app.torchrunner.ai/api/v1
  baseurl_source: declared
  description: The Comparison Data.csv API from Torchrunner, for comparison data.csv.
  name: Torchrunner Comparison Data.csv API
  slug: torchrunner-ai-comparison-data-csv-api
- baseURL: https://app.torchrunner.ai/api/v1
  baseurl_source: declared
  description: The Comparison Data.json API from Torchrunner, for comparison data.json.
  name: Torchrunner Comparison Data.json API
  slug: torchrunner-ai-comparison-data-json-api
- baseURL: https://api.runnerid.torchrunner.ai
  baseurl_source: declared
  description: The Console API from Torchrunner, for console.
  name: Torchrunner Console API
  slug: torchrunner-ai-console-api
- baseURL: https://app.torchrunner.ai
  baseurl_source: declared
  description: The CRM API from Torchrunner, for crm.
  name: Torchrunner CRM API
  slug: torchrunner-ai-crm-api
- baseURL: https://api.runnerid.torchrunner.ai
  baseurl_source: declared
  description: Discovery documents. No API key.
  name: Torchrunner Docs API
  slug: torchrunner-ai-docs-api
- baseURL: https://api.runnerid.torchrunner.ai
  baseurl_source: declared
  description: The Downloads API from Torchrunner, for downloads.
  name: Torchrunner Downloads API
  slug: torchrunner-ai-downloads-api
- baseURL: https://api.runnerid.torchrunner.ai
  baseurl_source: declared
  description: The Extension API from Torchrunner, for extension.
  name: Torchrunner Extension API
  slug: torchrunner-ai-extension-api
- baseURL: https://api.runnerid.torchrunner.ai
  baseurl_source: declared
  description: Steps an agent hands runnerID to finish in its own browser. Bearer API key.
  name: Torchrunner Handoffs API
  slug: torchrunner-ai-handoffs-api
- baseURL: https://api.runnerid.torchrunner.ai
  baseurl_source: declared
  description: Process and database checks. No API key.
  name: Torchrunner Health API
  slug: torchrunner-ai-health-api
- baseURL: https://api.runnerid.torchrunner.ai
  baseurl_source: declared
  description: Identity records, events, and revoke. Bearer API key.
  name: Torchrunner Identities API
  slug: torchrunner-ai-identities-api
- baseURL: https://app.torchrunner.ai
  baseurl_source: declared
  description: The Identity API from Torchrunner, for identity.
  name: Torchrunner Identity API
  slug: torchrunner-ai-identity-api
- baseURL: https://app.torchrunner.ai
  baseurl_source: declared
  description: The Knowledge base API from Torchrunner, for knowledge base.
  name: Torchrunner Knowledge base API
  slug: torchrunner-ai-knowledge-base-api
- baseURL: https://api.runnerid.torchrunner.ai
  baseurl_source: declared
  description: Hosted MCP server. Bearer API key.
  name: Torchrunner MCP API
  slug: torchrunner-ai-mcp-api
- baseURL: https://api.runnerid.torchrunner.ai
  baseurl_source: declared
  description: 'What the owner console does, as JSON. An API key alone is refused: a console session, or the account key with the partner key.'
  name: Torchrunner Owner API
  slug: torchrunner-ai-owner-api
- baseURL: https://api.runnerid.torchrunner.ai
  baseurl_source: declared
  description: Per-identity site policy. Bearer API key.
  name: Torchrunner Policy API
  slug: torchrunner-ai-policy-api
- baseURL: https://api.runnerid.torchrunner.ai
  baseurl_source: declared
  description: The Relay Executor API from Torchrunner, for relay executor.
  name: Torchrunner Relay Executor API
  slug: torchrunner-ai-relay-executor-api
- baseURL: https://api.runnerid.torchrunner.ai
  baseurl_source: declared
  description: Saved browser sessions. Bearer API key.
  name: Torchrunner Sessions API
  slug: torchrunner-ai-sessions-api
- baseURL: https://api.runnerid.torchrunner.ai
  baseurl_source: declared
  description: The Signup API from Torchrunner, for signup.
  name: Torchrunner Signup API
  slug: torchrunner-ai-signup-api
- baseURL: https://app.torchrunner.ai
  baseurl_source: declared
  description: The Tasks API from Torchrunner, for tasks.
  name: Torchrunner Tasks API
  slug: torchrunner-ai-tasks-api
- baseURL: https://api.runnerid.torchrunner.ai
  baseurl_source: declared
  description: Logins, keys, cards, authenticator codes, and server fill. Bearer API key.
  name: Torchrunner Vault API
  slug: torchrunner-ai-vault-api
- baseURL: https://api.runnerid.torchrunner.ai
  baseurl_source: declared
  description: Provider callbacks. Svix signature, not an API key.
  name: Torchrunner Webhooks API
  slug: torchrunner-ai-webhooks-api
- baseURL: https://api.runnerid.torchrunner.ai
  baseurl_source: declared
  description: The Inbox API from Torchrunner, for inbox.
  name: Torchrunner Inbox API
  slug: torchrunner-ai-inbox-api
artifact_total: 60
common:
- group: agent
  href: https://artifacts.apis.io/torchrunner-ai/agentic-access/torchrunner-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/torchrunner-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/torchrunner-ai/rate-limits/torchrunner-ai-runnerid-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/torchrunner-ai-runnerid-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/torchrunner-ai/rate-limits/torchrunner-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/torchrunner-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/torchrunner-ai/plans/torchrunner-ai-runnerid-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/torchrunner-ai-runnerid-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/torchrunner-ai/plans/torchrunner-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/torchrunner-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/torchrunner-ai/rules/torchrunner-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/torchrunner-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/torchrunner-ai/json-ld/torchrunner-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/torchrunner-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/torchrunner-ai/vocabulary/torchrunner-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/torchrunner-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/torchrunner-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/torchrunner-ai/data-model/torchrunner-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/torchrunner-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/torchrunner-ai/changelog/torchrunner-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/torchrunner-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/torchrunner-ai/conventions/torchrunner-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/torchrunner-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/torchrunner-ai/lifecycle/torchrunner-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/torchrunner-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/torchrunner-ai/errors/torchrunner-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/torchrunner-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/torchrunner-ai/errors/torchrunner-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/torchrunner-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/torchrunner-ai/conformance/torchrunner-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/torchrunner-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/torchrunner-ai/llms/torchrunner-ai-runnerid-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/torchrunner-ai-runnerid-llms.txt
- group: agent
  href: https://artifacts.apis.io/torchrunner-ai/llms/torchrunner-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/torchrunner-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/torchrunner-ai/mcp/torchrunner-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/torchrunner-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/torchrunner-ai/mcp/torchrunner-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/torchrunner-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/torchrunner-ai/well-known/torchrunner-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/torchrunner-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/torchrunner-ai/well-known/torchrunner-ai-runnerid-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/torchrunner-ai-runnerid-security.txt
- group: agent
  href: https://artifacts.apis.io/torchrunner-ai/well-known/torchrunner-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/torchrunner-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/torchrunner-ai/hosts/torchrunner-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/torchrunner-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/torchrunner-ai/integrations/torchrunner-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/torchrunner-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/torchrunner-ai/vendors/torchrunner-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/torchrunner-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/torchrunner-ai/packages/torchrunner-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/torchrunner-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/torchrunner-ai/packages/torchrunner-ai-packages.yml
  title: ''
  type: Packages
  url: packages/torchrunner-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/torchrunner-ai/authentication/torchrunner-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/torchrunner-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/torchrunner-ai/security/torchrunner-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/torchrunner-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/torchrunner-ai/security/torchrunner-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/torchrunner-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/torchrunner-ai/security/torchrunner-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/torchrunner-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://torchrunner.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://torchrunner.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://torchrunner.ai/docs/api
- group: company
  title: ''
  type: Blog
  url: https://torchrunner.ai/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://torchrunner.ai/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://torchrunner.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://app.torchrunner.ai/login
- group: start
  title: ''
  type: SignUp
  url: https://app.torchrunner.ai/book/casey-slevin/intro
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://torchrunner.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://torchrunner.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://torchrunner.ai/support
- group: auth
  title: ''
  type: Security
  url: https://torchrunner.ai/security
- group: other
  title: ''
  type: Subprocessors
  url: https://torchrunner.ai/subprocessors
- group: company
  title: ''
  type: About
  url: https://torchrunner.ai/about
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://torchrunner.ai/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://torchrunner.ai/dpa
- group: other
  title: ''
  type: DataResidency
  url: https://torchrunner.ai/security
- group: other
  title: ''
  type: ExitAssistance
  url: https://torchrunner.ai/pricing
created: '2026-12-24'
description: Torchrunner, Inc. (Delaware) makes Torchrunner, an operations app for fractional executives and consultancies that puts clients, email, phone, calendar, projects, documents, marketing and the practice's own books in one workspace, with the Archie AI assistant and repeatable Runners. Developers reach a workspace through a bearer-token Public API (CRM leads, contacts, companies, tasks, knowledge base, booking, agreements and inbox) and a remote MCP server with OAuth 2.1 sign-in. Torchrunner also runs runnerID by Torchrunner, a cross-platform agent identity service that logs browser agents into websites, types saved passwords without exposing them to the model, catches authenticator and emailed codes, keeps sessions and asks the owner before risky actions, exposed as a REST API, a remote MCP server and Stagehand, Playwright and Python helpers.
image: https://torchrunner.ai/og-share-card.png?v=20261216
json_schemas:
- name: CardRecord
  property_count: 14
  slug: torchrunner-ai-card-record
- name: Company
  property_count: 15
  slug: torchrunner-ai-company
- name: Contact
  property_count: 16
  slug: torchrunner-ai-contact
- name: LeadCreateInput
  property_count: 21
  slug: torchrunner-ai-lead-create-input
- name: Lead
  property_count: 25
  slug: torchrunner-ai-lead
- name: LeadUpdateInput
  property_count: 21
  slug: torchrunner-ai-lead-update-input
- name: OnePasswordConnection
  property_count: 11
  slug: torchrunner-ai-one-password-connection
- name: OnePasswordSyncReport
  property_count: 12
  slug: torchrunner-ai-one-password-sync-report
- name: OwnerApproval
  property_count: 15
  slug: torchrunner-ai-owner-approval
- name: Run
  property_count: 20
  slug: torchrunner-ai-run
- name: SaveCardRequest
  property_count: 10
  slug: torchrunner-ai-save-card-request
- name: Task
  property_count: 15
  slug: torchrunner-ai-task
jsonld:
- class_count: 86
  name: Torchrunner Ai Context
  property_count: 263
  slug: torchrunner-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.runnerid.torchrunner.ai requiring OAuth; 74 tools listed.
  name: Torchrunner MCP Server
  slug: torchrunner-ai-mcp-yml
modified: '2026-12-24'
name: Torchrunner
nav: Providers
network: true
overview: 'Torchrunner publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 31 APIs, including Comparison Data API, Agreements API, Approvals API, and 28 more. Tagged areas include Company, CRM, Business Operations, Professional Services, and AI Agents.


  The Torchrunner catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Torchrunner''s developer surface includes changelog, authentication, documentation, API reference, engineering blog, pricing, signup flow, and 43 more developer resources.'
plans:
- name: Torchrunner Plans Pricing
  plan_count: 3
  slug: torchrunner-ai-plans-pricing
- name: Torchrunner Runnerid Plans Pricing
  plan_count: 5
  slug: torchrunner-ai-runnerid-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 3
  name: Torchrunner Rate Limits
  slug: torchrunner-ai-rate-limits
- limit_count: 1
  name: Torchrunner Runnerid Rate Limits
  slug: torchrunner-ai-runnerid-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Torchrunner API Rules
  rule_count: 59
  severity_counts:
    error: 36
    hint: 0
    info: 7
    warn: 16
  slug: torchrunner-ai-rules
score:
  band: strong
  composite: 64.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.02
      facet: regulatory
      mean: 15.1
      score: 55.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.13
  coverage:
    artifact_dirs: 26
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 72.1
    developer_ergonomics: 43.6
    discoverability: 90.0
    operational_transparency: 52.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 86.2
      derived: 0
      marker_coverage: 96.6
      total: 29
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 55.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Torchrunner Authentication
  slug: torchrunner-ai-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Torchrunner Domain Security
  slug: torchrunner-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Torchrunner Vulnerability Disclosure
  slug: torchrunner-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Torchrunner Trust Center
  slug: torchrunner-ai-trust-center
  summary_line: trust center published
skill_count: 5
skills:
- name: capture-lead-and-follow-up
  slug: torchrunner-ai-capture-lead-and-follow-up
  url: https://artifacts.apis.io/torchrunner-ai/skills/torchrunner-ai-capture-lead-and-follow-up.md
- name: runnerid-handoff-step
  slug: torchrunner-ai-runnerid-handoff-step
  url: https://artifacts.apis.io/torchrunner-ai/skills/torchrunner-ai-runnerid-handoff-step.md
- name: runnerid-owner-approval
  slug: torchrunner-ai-runnerid-owner-approval
  url: https://artifacts.apis.io/torchrunner-ai/skills/torchrunner-ai-runnerid-owner-approval.md
- name: runnerid-sign-agent-in
  slug: torchrunner-ai-runnerid-sign-agent-in
  url: https://artifacts.apis.io/torchrunner-ai/skills/torchrunner-ai-runnerid-sign-agent-in.md
- name: triage-inbox-messages
  slug: torchrunner-ai-triage-inbox-messages
  url: https://artifacts.apis.io/torchrunner-ai/skills/torchrunner-ai-triage-inbox-messages.md
slug: torchrunner-ai
tags:
- Company
- CRM
- Business Operations
- Professional Services
- AI Agents
- Agent Identity
- Browser Automation
- Credential Management
- MCP
- Productivity
website: https://torchrunner.ai/
---
