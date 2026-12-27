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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 56
  human_in_the_loop: 1
  name: CallPayMin Agentic Access
  operation_count: 97
  slug: callpaymin-io-agentic-access
  summary_line: 97 operations · 56 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.callpaymin.io
  baseurl_source: declared
  description: The AI Summaries API from CallPayMin, for ai summaries.
  name: CallPayMin AI Summaries API
  slug: callpaymin-io-ai-summaries-api
- baseURL: https://api.callpaymin.io
  baseurl_source: declared
  description: Video/audio call sessions
  name: CallPayMin Calls API
  slug: callpaymin-io-calls-api
- baseURL: https://api.callpaymin.io
  baseurl_source: declared
  description: Chat messaging sessions
  name: CallPayMin Chats API
  slug: callpaymin-io-chats-api
- baseURL: https://api.callpaymin.io
  baseurl_source: declared
  description: Expert management and payouts
  name: CallPayMin Experts API
  slug: callpaymin-io-experts-api
- baseURL: https://api.callpaymin.io
  baseurl_source: declared
  description: API health and status
  name: CallPayMin Health API
  slug: callpaymin-io-health-api
- baseURL: https://api.callpaymin.io
  baseurl_source: declared
  description: Job postings for expert marketplace
  name: CallPayMin Jobs API
  slug: callpaymin-io-jobs-api
- baseURL: https://api.callpaymin.io
  baseurl_source: declared
  description: Multi-participant meeting rooms with per-minute billing per user
  name: CallPayMin Meeting Rooms API
  slug: callpaymin-io-meeting-rooms-api
- baseURL: https://api.callpaymin.io
  baseurl_source: declared
  description: Organization management and billing
  name: CallPayMin Organization API
  slug: callpaymin-io-organization-api
- baseURL: https://api.callpaymin.io
  baseurl_source: declared
  description: The Recording API from CallPayMin, for recording.
  name: CallPayMin Recording API
  slug: callpaymin-io-recording-api
- baseURL: https://api.callpaymin.io
  baseurl_source: declared
  description: AI-powered summaries
  name: CallPayMin Summaries API
  slug: callpaymin-io-summaries-api
- baseURL: https://api.callpaymin.io
  baseurl_source: declared
  description: User management and billing
  name: CallPayMin Users API
  slug: callpaymin-io-users-api
- baseURL: https://api.callpaymin.io
  baseurl_source: declared
  description: Webhook configuration and delivery history
  name: CallPayMin Webhooks API
  slug: callpaymin-io-webhooks-api
- baseURL: https://api.callpaymin.io
  baseurl_source: declared
  description: Screen-sharing work sessions with experts
  name: CallPayMin Work Sessions API
  slug: callpaymin-io-work-sessions-api
artifact_total: 35
common:
- group: agent
  href: https://artifacts.apis.io/callpaymin-io/agentic-access/callpaymin-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/callpaymin-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/callpaymin-io/rate-limits/callpaymin-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/callpaymin-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/callpaymin-io/plans/callpaymin-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/callpaymin-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/callpaymin-io/rules/callpaymin-io-rules.yml
  title: ''
  type: Spectral
  url: rules/callpaymin-io-rules.yml
- group: design
  href: https://artifacts.apis.io/callpaymin-io/json-ld/callpaymin-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/callpaymin-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/callpaymin-io/vocabulary/callpaymin-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/callpaymin-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/callpaymin-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/callpaymin-io/data-model/callpaymin-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/callpaymin-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/callpaymin-io/conventions/callpaymin-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/callpaymin-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/callpaymin-io/sandbox/callpaymin-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/callpaymin-io-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.callpaymin.io/security
- group: auth
  href: https://artifacts.apis.io/callpaymin-io/scopes/callpaymin-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/callpaymin-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/callpaymin-io/lifecycle/callpaymin-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/callpaymin-io-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/callpaymin-io/errors/callpaymin-io-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/callpaymin-io-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/callpaymin-io/errors/callpaymin-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/callpaymin-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/callpaymin-io/conformance/callpaymin-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/callpaymin-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/callpaymin-io/overlays/callpaymin-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/callpaymin-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/callpaymin-io/llms/callpaymin-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/callpaymin-io-llms.txt
- group: build
  href: https://artifacts.apis.io/callpaymin-io/mcp/callpaymin-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/callpaymin-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/callpaymin-io/mcp/callpaymin-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/callpaymin-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/callpaymin-io/well-known/callpaymin-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/callpaymin-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/callpaymin-io/hosts/callpaymin-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/callpaymin-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/callpaymin-io/integrations/callpaymin-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/callpaymin-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/callpaymin-io/vendors/callpaymin-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/callpaymin-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/callpaymin-io/authentication/callpaymin-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/callpaymin-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.callpaymin.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.callpaymin.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.callpaymin.io/api-docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.callpaymin.io/guides
- group: company
  title: ''
  type: Blog
  url: https://www.callpaymin.io/blog
- group: operate
  title: ''
  type: Support
  url: https://www.callpaymin.io/help-center
- group: operate
  title: ''
  type: Contact
  url: https://www.callpaymin.io/contact
- group: company
  title: ''
  type: About
  url: https://www.callpaymin.io/about
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/callpaymin
- group: start
  title: ''
  type: Login
  url: https://www.callpaymin.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.callpaymin.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.callpaymin.io/privacy
- group: auth
  title: ''
  type: Security
  url: https://www.callpaymin.io/security
- group: operate
  title: ''
  type: StatusPage
  url: https://www.callpaymin.io/status
- group: auth
  href: https://artifacts.apis.io/callpaymin-io/security/callpaymin-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/callpaymin-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/callpaymin-io/security/callpaymin-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/callpaymin-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/callpaymin-io/security/callpaymin-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/callpaymin-io-domain-security.yml
- group: agent
  title: ''
  type: LLMsTxt
  url: https://callpaymin.io/llms.txt
created: '2026-12-24'
description: CallPayMin (operated by CallPayMin LLC) is an online platform where people hire, call and meet with experts and pay by the minute. It offers tracked work sessions (CallPayMin Work) with screen sharing, screenshots and time records, one-to-one expert calls by voice or video billed per second at a displayed per-minute rate, and paid group meeting rooms where each attendee pays for their own time. Companies can embed pay-per-minute calling in their own products through the separate CallPayMin Business API, documented with an interactive Swagger reference and an OpenAPI definition.
image: https://www.callpaymin.io/og-image.png?v=2026-11-19
json_schemas:
- name: JobApplication
  property_count: 16
  slug: callpaymin-io-job-application
- name: Organization
  property_count: 9
  slug: callpaymin-io-organization
- name: Plan
  property_count: 8
  slug: callpaymin-io-plan
- name: Room
  property_count: 21
  slug: callpaymin-io-room
- name: Transaction
  property_count: 15
  slug: callpaymin-io-transaction
- name: WorkSession
  property_count: 32
  slug: callpaymin-io-work-session
jsonld:
- class_count: 25
  name: Callpaymin Io Context
  property_count: 157
  slug: callpaymin-io-context
layout: provider
mcp_servers:
- description: Official remote MCP server for Callpaymin, published in the official MCP Registry as io.github.callpaymin/callpaymin ("Find experts, check availability, and book pay-per-minute calls on Callpaymin.").
  name: Callpaymin MCP Server
  slug: callpaymin
modified: '2026-12-24'
name: CallPayMin
nav: Providers
network: true
overview: 'CallPayMin publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including AI Summaries API, Calls API, Chats API, and 10 more. Tagged areas include Company, Expert Marketplace, Pay-per-minute, Video Calls, and Voice Calls.


  The CallPayMin catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CallPayMin''s developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, engineering blog, support, and 36 more developer resources.'
plans:
- name: CallPayMin Plans Pricing
  plan_count: 10
  slug: callpaymin-io-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 10
  name: CallPayMin Rate Limits
  slug: callpaymin-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: CallPayMin API Rules
  rule_count: 52
  severity_counts:
    error: 47
    hint: 0
    info: 2
    warn: 3
  slug: callpaymin-io-rules
scopes:
- name: CallPayMin Scopes
  scope_count: 18
  slug: callpaymin-io-scopes
  summary_line: 18 scopes
score:
  band: strong
  composite: 66.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.54
      facet: regulatory
      mean: 19.5
      score: 43.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.03
  coverage:
    artifact_dirs: 30
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 66.0
    contract_governance: 35.6
    contract_quality: 71.6
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 57.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 13
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 43.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: CallPayMin Authentication
  slug: callpaymin-io-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: CallPayMin Domain Security
  slug: callpaymin-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: CallPayMin Vulnerability Disclosure
  slug: callpaymin-io-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: CallPayMin Trust Center
  slug: callpaymin-io-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA, GDPR
skill_count: 5
skills:
- name: configure-webhooks
  slug: callpaymin-io-configure-webhooks
  url: https://artifacts.apis.io/callpaymin-io/skills/callpaymin-io-configure-webhooks.md
- name: host-a-paid-meeting-room
  slug: callpaymin-io-host-a-paid-meeting-room
  url: https://artifacts.apis.io/callpaymin-io/skills/callpaymin-io-host-a-paid-meeting-room.md
- name: post-a-job-and-hire
  slug: callpaymin-io-post-a-job-and-hire
  url: https://artifacts.apis.io/callpaymin-io/skills/callpaymin-io-post-a-job-and-hire.md
- name: run-a-pay-per-minute-call
  slug: callpaymin-io-run-a-pay-per-minute-call
  url: https://artifacts.apis.io/callpaymin-io/skills/callpaymin-io-run-a-pay-per-minute-call.md
- name: run-a-tracked-work-session
  slug: callpaymin-io-run-a-tracked-work-session
  url: https://artifacts.apis.io/callpaymin-io/skills/callpaymin-io-run-a-tracked-work-session.md
slug: callpaymin-io
tags:
- Company
- Expert Marketplace
- Pay-per-minute
- Video Calls
- Voice Calls
- Paid Meetings
- Freelance Work
- Payments
website: https://www.callpaymin.io/
---
