---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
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
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Streamable HTTP MCP server for a GPT Business workspace. Assistants read the business profile, schedule, jobs, contacts, quotes, invoices, pipeline and messages, run quote and invoice calculato
  name: GPT Business MCP Server
  slug: gptbusiness-io-mcp-server
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/gptbusiness-io/rate-limits/gptbusiness-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gptbusiness-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gptbusiness-io/plans/gptbusiness-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gptbusiness-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gptbusiness-io/components/gptbusiness-io-components.yml
  title: ''
  type: Components
  url: components/gptbusiness-io-components.yml
- group: design
  href: https://artifacts.apis.io/gptbusiness-io/conventions/gptbusiness-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/gptbusiness-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/gptbusiness-io/conventions/gptbusiness-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gptbusiness-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://gptbusiness.io/privacy/
- group: auth
  href: https://artifacts.apis.io/gptbusiness-io/authentication/gptbusiness-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gptbusiness-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/gptbusiness-io/scopes/gptbusiness-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/gptbusiness-io-scopes.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.gptbusiness.io/
- group: design
  href: https://artifacts.apis.io/gptbusiness-io/lifecycle/gptbusiness-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gptbusiness-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gptbusiness-io/conformance/gptbusiness-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gptbusiness-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gptbusiness-io/llms/gptbusiness-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gptbusiness-io-llms.txt
- group: other
  href: https://artifacts.apis.io/gptbusiness-io/a2a/gptbusiness-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/gptbusiness-io-a2a.yml
- group: agent
  href: https://artifacts.apis.io/gptbusiness-io/mcp/gptbusiness-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gptbusiness-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/gptbusiness-io/well-known/gptbusiness-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gptbusiness-io-security.txt
- group: auth
  href: https://artifacts.apis.io/gptbusiness-io/well-known/gptbusiness-io-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gptbusiness-io-app-security.txt
- group: agent
  href: https://artifacts.apis.io/gptbusiness-io/well-known/gptbusiness-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gptbusiness-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/gptbusiness-io/hosts/gptbusiness-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/gptbusiness-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/gptbusiness-io/integrations/gptbusiness-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/gptbusiness-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/gptbusiness-io/vendors/gptbusiness-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/gptbusiness-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/gptbusiness-io/security/gptbusiness-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gptbusiness-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gptbusiness-io/security/gptbusiness-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gptbusiness-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gptbusiness.io/
- group: docs
  title: ''
  type: Documentation
  url: https://gptbusiness.io/resources/
- group: company
  title: ''
  type: Blog
  url: https://gptbusiness.io/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://gptbusiness.io/pricing/
- group: operate
  title: ''
  type: Support
  url: https://gptbusiness.io/support/
- group: operate
  title: ''
  type: HelpCenter
  url: https://gptbusiness.io/help/
- group: start
  title: ''
  type: SignUp
  url: https://app.gptbusiness.io/signup/
- group: start
  title: ''
  type: Login
  url: https://app.gptbusiness.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gptbusiness.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gptbusiness.io/privacy/
- group: build
  title: ''
  type: Integrations
  url: https://gptbusiness.io/integrations/
- group: company
  title: ''
  type: About
  url: https://gptbusiness.io/about/
- group: operate
  title: ''
  type: FAQ
  url: https://gptbusiness.io/faq/
- group: design
  title: ''
  type: AccessibilityConformance
  url: https://gptbusiness.io/accessibility/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://gptbusiness.io/privacy/
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://gptbusiness.io/privacy/
- group: operate
  title: ''
  type: IncidentNotification
  url: https://gptbusiness.io/trust/data-processing-agreement/
- group: other
  title: ''
  type: ExitAssistance
  url: https://gptbusiness.io/trust/data-processing-agreement/
- group: other
  title: ''
  type: DataResidency
  url: https://gptbusiness.io/trust/data-processing-agreement/
- group: other
  title: ''
  type: AITransparency
  url: https://gptbusiness.io/pricing/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.gptbusiness.io/mcp
  - status: 200
    url: https://gptbusiness.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: GPT Business, run by Autonomized LLC, makes Box, an AI manager for small service businesses that answers calls and texts 24/7 from the business's own number, runs inbound and outbound sales, books jobs, sends quotes and invoices, and keeps a connected CRM. It publishes a remote MCP connector (OAuth 2.1 with PKCE) that lets Claude, ChatGPT and other assistants read a workspace's schedule, contacts, quotes, invoices and messages and propose changes a person approves in the app. GPT Business is independent and not affiliated with OpenAI or ChatGPT Business.
image: https://gptbusiness.io/img/og-box.png
layout: provider
mcp_servers:
- description: Read your GPT Business workspace, calculate quotes and invoices, and prepare business drafts.
  name: GPT Business MCP Server
  slug: io-gptbusiness-gpt-business
modified: '2026-12-25'
name: GPT Business
nav: Providers
network: true
overview: 'GPT Business is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Receptionist, CRM, and Small Business.


  GPT Business'' developer surface includes authentication, documentation, engineering blog, pricing, support, signup flow, FAQ, and 35 more developer resources.'
plans:
- name: GPT Business Plans Pricing
  plan_count: 4
  slug: gptbusiness-io-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 1
  name: GPT Business Rate Limits
  slug: gptbusiness-io-rate-limits
scopes:
- name: GPT Business Scopes
  scope_count: 3
  slug: gptbusiness-io-scopes
  summary_line: 3 scopes
score:
  band: developing
  composite: 41.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 7.28
      facet: regulatory
      mean: 15.1
      score: 63.6
      weight: 0.15
    base: 34.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.46
  coverage:
    artifact_dirs: 17
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 85.0
    operational_transparency: 42.9
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 63.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: GPT Business Authentication
  slug: gptbusiness-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: GPT Business Domain Security
  slug: gptbusiness-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: GPT Business Vulnerability Disclosure
  slug: gptbusiness-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: gptbusiness-io
tags:
- Company
- Artificial Intelligence
- AI Receptionist
- CRM
- Small Business
- MCP
- Home Services
- Scheduling
website: https://gptbusiness.io/
---
