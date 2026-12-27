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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 58.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 39
  human_in_the_loop: 2
  name: ImpulseMail Agentic Access
  operation_count: 75
  slug: impulsemail-io-agentic-access
  summary_line: 75 operations · 39 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: Hosted remote MCP server (Streamable HTTP, OAuth 2.1 with PKCE and dynamic client registration) and local stdio package exposing ImpulseMail sending, domain, webhook, template, deliverability and repo
  name: ImpulseMail MCP Server
  slug: impulsemail-mcp-server
- baseURL: https://api.impulsemail.io
  baseurl_source: declared
  description: Scoped SMTP/API credential lifecycle and workspace team RBAC (full scope)
  name: ImpulseMail Credentials & Team API
  slug: impulsemail-io-credentials-team-api
- baseURL: https://api.impulsemail.io
  baseurl_source: declared
  description: Tracking settings, DMARC aggregate reports, and gateway health
  name: ImpulseMail Deliverability API
  slug: impulsemail-io-deliverability-api
- baseURL: https://api.impulsemail.io
  baseurl_source: declared
  description: The Deliverability & DMARC API from ImpulseMail, for deliverability & dmarc.
  name: ImpulseMail Deliverability & DMARC API
  slug: impulsemail-io-deliverability-dmarc-api
- baseURL: https://api.impulsemail.io
  baseurl_source: declared
  description: Sending domain CRUD, Hosted BIMI, authoritative DNS verification, and live deliverability audits (full scope)
  name: ImpulseMail Domains API
  slug: impulsemail-io-domains-api
- baseURL: https://api.impulsemail.io
  baseurl_source: declared
  description: Delivery telemetry and bounce/complaint suppression management (full scope)
  name: ImpulseMail Events & Suppressions API
  slug: impulsemail-io-events-suppressions-api
- baseURL: https://api.impulsemail.io
  baseurl_source: declared
  description: Inbound MX email-to-webhook parsing routes (full scope)
  name: ImpulseMail Inbound API
  slug: impulsemail-io-inbound-api
- baseURL: https://api.impulsemail.io
  baseurl_source: declared
  description: Delivery timelines, resend, and scheduled queue management (full scope)
  name: ImpulseMail Messages & Scheduling API
  slug: impulsemail-io-messages-scheduling-api
- baseURL: https://api.impulsemail.io
  baseurl_source: declared
  description: Delivery KPI summaries, interactive chart time-series, and live readiness audits (full scope)
  name: ImpulseMail Reports & Testing API
  slug: impulsemail-io-reports-testing-api
- baseURL: https://api.impulsemail.io
  baseurl_source: declared
  description: Single and batch email sending (send or full scope)
  name: ImpulseMail Send API
  slug: impulsemail-io-send-api
- baseURL: https://api.impulsemail.io
  baseurl_source: declared
  description: Template Studio CRUD (full scope)
  name: ImpulseMail Templates API
  slug: impulsemail-io-templates-api
- baseURL: https://api.impulsemail.io
  baseurl_source: declared
  description: Event webhook endpoint CRUD, signed test deliveries, delivery logs, and replay (full scope)
  name: ImpulseMail Webhooks API
  slug: impulsemail-io-webhooks-api
artifact_total: 30
common:
- group: auth
  href: https://artifacts.apis.io/impulsemail-io/well-known/impulsemail-io-impulsehosting-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/impulsemail-io-impulsehosting-security.txt
- group: agent
  href: https://artifacts.apis.io/impulsemail-io/agentic-access/impulsemail-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/impulsemail-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/impulsemail-io/rate-limits/impulsemail-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/impulsemail-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/impulsemail-io/plans/impulsemail-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/impulsemail-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/impulsemail-io/rules/impulsemail-io-rules.yml
  title: ''
  type: Spectral
  url: rules/impulsemail-io-rules.yml
- group: design
  href: https://artifacts.apis.io/impulsemail-io/json-ld/impulsemail-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/impulsemail-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/impulsemail-io/vocabulary/impulsemail-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/impulsemail-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/impulsemail-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/impulsemail-io/data-model/impulsemail-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/impulsemail-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/impulsemail-io/cli/impulsemail-io-cli.yml
  title: ''
  type: CLI
  url: cli/impulsemail-io-cli.yml
- group: design
  href: https://artifacts.apis.io/impulsemail-io/conventions/impulsemail-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/impulsemail-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/impulsemail-io/conventions/impulsemail-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/impulsemail-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/impulsemail-io/sandbox/impulsemail-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/impulsemail-io-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://impulsemail.io/trust
- group: auth
  title: ''
  type: Security
  url: https://impulsehosting.com/security
- group: design
  href: https://artifacts.apis.io/impulsemail-io/lifecycle/impulsemail-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/impulsemail-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/impulsemail-io/errors/impulsemail-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/impulsemail-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/impulsemail-io/errors/impulsemail-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/impulsemail-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/impulsemail-io/conformance/impulsemail-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/impulsemail-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/impulsemail-io/llms/impulsemail-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/impulsemail-io-llms.txt
- group: build
  href: https://artifacts.apis.io/impulsemail-io/mcp/impulsemail-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/impulsemail-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/impulsemail-io/mcp/impulsemail-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/impulsemail-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/impulsemail-io/well-known/impulsemail-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/impulsemail-io-security.txt
- group: agent
  href: https://artifacts.apis.io/impulsemail-io/well-known/impulsemail-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/impulsemail-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/impulsemail-io/hosts/impulsemail-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/impulsemail-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/impulsemail-io/integrations/impulsemail-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/impulsemail-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/impulsemail-io/vendors/impulsemail-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/impulsemail-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/impulsemail-io/packages/impulsemail-io-packages.yml
  title: ''
  type: Packages
  url: packages/impulsemail-io-packages.yml
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@impulsemail/sdk
- group: auth
  href: https://artifacts.apis.io/impulsemail-io/authentication/impulsemail-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/impulsemail-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/impulsemail-io/security/impulsemail-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/impulsemail-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/impulsemail-io/security/impulsemail-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/impulsemail-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/impulsemail-io/security/impulsemail-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/impulsemail-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://impulsemail.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.impulsemail.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.impulsemail.io/developers
- group: docs
  title: ''
  type: APIReference
  url: https://docs.impulsemail.io/developers/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.impulsemail.io/tutorials/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://impulsemail.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://impulsemail.io/signup
- group: start
  title: ''
  type: Login
  url: https://app.impulsemail.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://impulsemail.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://impulsemail.io/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ImpulseHosting
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://impulsemail.io/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://impulsemail.io/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://impulsemail.io/dpa
created: '2026-12-25'
description: ImpulseMail is a transactional and broadcast email delivery service from Impulse Hosting (Practical Objects, LLC dba Impulse Hosting). It offers an SMTP relay at smtp.impulsemail.io and an HTTP REST API at api.impulsemail.io for sending and batch sending, scheduling, sending-domain authentication (DKIM, SPF, DMARC, Hosted BIMI, MTA-STS, TLS-RPT), signed webhooks with replay, inbound email parsing, suppressions, templates, analytics, pre-send validation and placement testing, plus official SDKs, a CLI, a Terraform provider and a hosted OAuth 2.1 MCP server.
image: https://impulsemail.io/og-image.png
json_schemas:
- name: SendAcceptedResponse
  property_count: 7
  slug: impulsemail-io-send-accepted-response
- name: SendEmailRequest
  property_count: 21
  slug: impulsemail-io-send-email-request
- name: SimulatedSendResponse
  property_count: 8
  slug: impulsemail-io-simulated-send-response
- name: TemplatePayload
  property_count: 5
  slug: impulsemail-io-template-payload
jsonld:
- class_count: 5
  name: Impulsemail Io Context
  property_count: 33
  slug: impulsemail-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.impulsemail.io requiring OAuth; 56 tools listed.
  name: ImpulseMail MCP Server
  slug: io-github-impulsehosting-impulsemail-mcp
modified: '2026-12-25'
name: ImpulseMail
nav: Providers
network: true
overview: 'ImpulseMail publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Credentials & Team API, Deliverability API, Deliverability & DMARC API, and 9 more. Tagged areas include Company, Email, Transactional Email, SMTP, and Email Deliverability.


  The ImpulseMail catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ImpulseMail''s developer surface includes CLI, sandbox, authentication, documentation, API reference, getting-started guide, pricing, and 40 more developer resources.'
plans:
- name: ImpulseMail Plans Pricing
  plan_count: 7
  slug: impulsemail-io-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 4
  name: ImpulseMail Rate Limits
  slug: impulsemail-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: ImpulseMail API Rules
  rule_count: 59
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 4
  slug: impulsemail-io-rules
score:
  band: exemplar
  composite: 72.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.24
      facet: regulatory
      mean: 15.1
      score: 50.0
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 65.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.68
  coverage:
    artifact_dirs: 27
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 78.2
    developer_ergonomics: 73.8
    discoverability: 85.0
    operational_transparency: 42.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 50.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: ImpulseMail Authentication
  slug: impulsemail-io-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: ImpulseMail Domain Security
  slug: impulsemail-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: ImpulseMail Vulnerability Disclosure
  slug: impulsemail-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: ImpulseMail Trust Center
  slug: impulsemail-io-trust-center
  summary_line: GDPR
skill_count: 4
skills:
- name: impulsemail-deliverability-check
  slug: impulsemail-io-deliverability-check
  url: https://artifacts.apis.io/impulsemail-io/skills/impulsemail-io-deliverability-check.md
- name: impulsemail-manage-webhooks
  slug: impulsemail-io-manage-webhooks
  url: https://artifacts.apis.io/impulsemail-io/skills/impulsemail-io-manage-webhooks.md
- name: impulsemail-send-transactional-email
  slug: impulsemail-io-send-transactional-email
  url: https://artifacts.apis.io/impulsemail-io/skills/impulsemail-io-send-transactional-email.md
- name: impulsemail-verify-sending-domain
  slug: impulsemail-io-verify-sending-domain
  url: https://artifacts.apis.io/impulsemail-io/skills/impulsemail-io-verify-sending-domain.md
slug: impulsemail-io
tags:
- Company
- Email
- Transactional Email
- SMTP
- Email Deliverability
- DMARC
- Webhook
- MCP
website: https://impulsemail.io/
---
