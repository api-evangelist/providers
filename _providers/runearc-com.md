---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: documented
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 173
  human_in_the_loop: 5
  name: Runearc Agentic Access
  operation_count: 297
  slug: runearc-com-agentic-access
  summary_line: 297 operations · 173 acting · 5 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.runearc.com
  baseurl_source: declared
  description: 'REST API for sending and receiving email on custom domains: inboxes, messages and threaded replies, the Emails API for transactional sending, domains, webhooks and events, contacts, templates, campaig'
  name: Runearc REST API
  slug: runearc-rest-api
- description: 'Hosted MCP server (streamable HTTP) giving AI agents Runearc inboxes: create inboxes, wait for verification emails, send, reply and manage the email workspace. Authenticated with an API key; a local s'
  name: Runearc MCP Server
  slug: runearc-mcp
artifact_total: 20
common:
- group: agent
  href: https://artifacts.apis.io/runearc-com/agentic-access/runearc-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/runearc-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/runearc-com/rate-limits/runearc-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/runearc-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/runearc-com/plans/runearc-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/runearc-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/runearc-com/rules/runearc-com-rules.yml
  title: ''
  type: Spectral
  url: rules/runearc-com-rules.yml
- group: design
  href: https://artifacts.apis.io/runearc-com/json-ld/runearc-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/runearc-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/runearc-com/vocabulary/runearc-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/runearc-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/runearc-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/runearc-com/data-model/runearc-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/runearc-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/runearc-com/changelog/runearc-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/runearc-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/runearc-com/conventions/runearc-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/runearc-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/runearc-com/conventions/runearc-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/runearc-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/runearc-com/lifecycle/runearc-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/runearc-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/runearc-com/errors/runearc-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/runearc-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/runearc-com/conformance/runearc-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/runearc-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/runearc-com/llms/runearc-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/runearc-com-llms.txt
- group: build
  href: https://artifacts.apis.io/runearc-com/mcp/runearc-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/runearc-com-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/runearc-com/well-known/runearc-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/runearc-com-security.txt
- group: auth
  href: https://artifacts.apis.io/runearc-com/well-known/runearc-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/runearc-com-app-security.txt
- group: agent
  href: https://artifacts.apis.io/runearc-com/well-known/runearc-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/runearc-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/runearc-com/hosts/runearc-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/runearc-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/runearc-com/integrations/runearc-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/runearc-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/runearc-com/vendors/runearc-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/runearc-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/runearc-com/packages/runearc-com-packages.yml
  title: ''
  type: SDKs
  url: packages/runearc-com-packages.yml
- group: build
  href: https://artifacts.apis.io/runearc-com/packages/runearc-com-packages.yml
  title: ''
  type: Packages
  url: packages/runearc-com-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://runearc.com/product/webhooks
- group: auth
  title: ''
  type: Security
  url: https://runearc.com/security
- group: company
  title: ''
  type: Website
  url: https://runearc.com/
- group: docs
  title: ''
  type: Documentation
  url: https://runearc.com/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://runearc.com/developers
- group: other
  title: ''
  type: APIsJSON
  url: https://runearc.com/.well-known/apis.json
- group: company
  title: ''
  type: Blog
  url: https://runearc.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://runearc.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.runearc.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/runearc-labs
- group: build
  title: ''
  type: Integrations
  url: https://runearc.com/integrations
- group: auth
  href: https://artifacts.apis.io/runearc-com/authentication/runearc-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/runearc-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/runearc-com/security/runearc-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/runearc-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/runearc-com/security/runearc-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/runearc-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/runearc-com/security/runearc-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/runearc-com-domain-security.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://runearc.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://runearc.com/legal/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://runearc.com/status
- group: operate
  title: ''
  type: ChangeLog
  url: https://runearc.com/changelog
created: '2026-12-18'
description: 'Runearc provides business email on your own domain: professional addresses, shared inboxes and mail-app access over IMAP/SMTP, plus a REST API for developers and AI agents to send and receive email, create inboxes, follow threaded conversations, reply in-thread, manage domains, contacts, templates, campaigns and sequences, and receive delivery and inbound events through signed webhooks. A hosted MCP server (API-key authenticated) and SDKs for Python, Go, PHP and Ruby expose the same surface to agents and applications.'
json_schemas:
- name: runearc_core__analytics_overview__OverviewReport_output
  property_count: 13
  slug: runearc-com-runearc-core-analytics-overview-overview-report-output
- name: runearc_core__auth__Me_output
  property_count: 16
  slug: runearc-com-runearc-core-auth-me-output
- name: runearc_core__conversations__Conversation_output
  property_count: 15
  slug: runearc-com-runearc-core-conversations-conversation-output
- name: runearc_core__domains__Domain_output
  property_count: 18
  slug: runearc-com-runearc-core-domains-domain-output
- name: runearc_core__emails__EmailRequest_input
  property_count: 16
  slug: runearc-com-runearc-core-emails-email-request-input
- name: runearc_core__orgs__Org_output
  property_count: 12
  slug: runearc-com-runearc-core-orgs-org-output
jsonld:
- class_count: 120
  name: Runearc Com Context
  property_count: 91
  slug: runearc-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.runearc.com over streamable HTTP requiring an API key; 91 tools listed.
  name: Runearc MCP server
  slug: runearc-mcp-server
modified: '2026-12-18'
name: Runearc
nav: Providers
network: true
overview: 'Runearc publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including REST API, and 1 more. Tagged areas include Email, Email API, Transactional Email, Inboxes, and Webhook.


  The Runearc catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Runearc''s developer surface includes changelog, documentation, engineering blog, pricing, authentication, and 38 more developer resources.'
plans:
- name: Runearc Plans Pricing
  plan_count: 4
  slug: runearc-com-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 2
  name: Runearc Rate Limits
  slug: runearc-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Runearc API Rules
  rule_count: 59
  severity_counts:
    error: 47
    hint: 0
    info: 3
    warn: 9
  slug: runearc-com-rules
score:
  band: strong
  composite: 62.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.36
      facet: regulatory
      mean: 15.1
      score: 37.5
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 58.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.73
  coverage:
    artifact_dirs: 27
    catalog_earned: 80.8
    catalog_earned_first_party: 20.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 66.6
    developer_ergonomics: 41.3
    discoverability: 88.3
    operational_transparency: 69.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 62.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: Runearc Authentication
  slug: runearc-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Runearc Domain Security
  slug: runearc-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Runearc Vulnerability Disclosure
  slug: runearc-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Runearc Trust Center
  slug: runearc-com-trust-center
  summary_line: trust center published
skill_count: 2
skills:
- name: agent-inbox-otp
  slug: runearc-com-agent-inbox-otp
  url: https://artifacts.apis.io/runearc-com/skills/runearc-com-agent-inbox-otp.md
- name: send-and-reply
  slug: runearc-com-send-and-reply
  url: https://artifacts.apis.io/runearc-com/skills/runearc-com-send-and-reply.md
slug: runearc-com
tags:
- Email
- Email API
- Transactional Email
- Inboxes
- Webhook
- MCP
- AI Agents
- Custom Domains
website: https://runearc.com/
---
