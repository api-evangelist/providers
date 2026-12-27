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
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Remote MCP server (Streamable HTTP) that lets Claude, ChatGPT, Cursor or any MCP client place real phone calls with an AI voice agent, start calls on template agents such as insurance checks, poll for
  name: Fyllr MCP Server
  slug: fyllr-mcp-server
- description: 'Signed webhooks in both directions: Fyllr POSTs the get_call result JSON to a customer destination when each call ends (X-Call-Signature HMAC-SHA256, retried after 1, 5 and 30 minutes), and each agent'
  name: Fyllr Agent Webhooks
  slug: fyllr-agent-webhooks
artifact_total: 11
asyncapis:
- description: ''
  name: Fyllr Io Webhooks
  slug: fyllr-io-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/fyllr-io/rate-limits/fyllr-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fyllr-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fyllr-io/plans/fyllr-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fyllr-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fyllr-io/asyncapi/fyllr-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/fyllr-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/fyllr-io/conventions/fyllr-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/fyllr-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/fyllr-io/conventions/fyllr-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fyllr-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/fyllr-io/sandbox/fyllr-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/fyllr-io-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://fyllr.io/security
- group: auth
  href: https://artifacts.apis.io/fyllr-io/security/fyllr-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fyllr-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fyllr-io/authentication/fyllr-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fyllr-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/fyllr-io/scopes/fyllr-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/fyllr-io-scopes.yml
- group: operate
  href: https://artifacts.apis.io/fyllr-io/lifecycle/fyllr-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/fyllr-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fyllr-io/lifecycle/fyllr-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fyllr-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fyllr-io/errors/fyllr-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/fyllr-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/fyllr-io/conformance/fyllr-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fyllr-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fyllr-io/mcp/fyllr-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fyllr-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/fyllr-io/well-known/fyllr-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fyllr-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/fyllr-io/hosts/fyllr-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/fyllr-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/fyllr-io/integrations/fyllr-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/fyllr-io-integration-edges.yml
- group: auth
  title: ''
  type: Security
  url: https://fyllr.io/security
- group: company
  title: ''
  type: Website
  url: https://fyllr.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://fyllr.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://fyllr.io/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://fyllr.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://fyllr.io/sign-up
- group: start
  title: ''
  type: Login
  url: https://fyllr.io/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fyllr.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fyllr.io/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://fyllr.io/status
- group: auth
  href: https://artifacts.apis.io/fyllr-io/security/fyllr-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/fyllr-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/fyllr-io/security/fyllr-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fyllr-io-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://fyllr.io/privacy
- group: other
  title: ''
  type: AITransparency
  url: https://fyllr.io/security
- group: operate
  title: ''
  type: IncidentNotification
  url: https://fyllr.io/privacy
- group: other
  title: ''
  type: ExitAssistance
  url: https://fyllr.io/terms
created: '2026-12-25'
description: Fyllr (operated by Saguaro Technologies LLC, an Arizona company) builds AI phone agents that answer, place and follow up on phone calls, texts and emails for businesses, with a dental product that verifies insurance benefits by phone and refills cancellations from a waitlist through Open Dental. Developers reach it through a remote MCP server at api.fyllr.io/mcp (Streamable HTTP, OAuth for Claude connectors or a bearer API key) that places calls and returns answers as structured data with the other party's quoted words, plus signed outbound webhooks for call results and signed inbound trigger URLs that start a call on an agent.
image: https://fyllr.io/icon.svg
layout: provider
mcp_servers:
- description: Remote MCP server at api.fyllr.io over streamable HTTP requiring OAuth; 6 tools listed.
  name: Fyllr MCP Server
  slug: io-fyllr-fyllr
modified: '2026-12-25'
name: Fyllr
nav: Providers
network: true
overview: 'Fyllr is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Phone Agents, Voice AI, MCP, and Telephony.


  The Fyllr catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Fyllr''s developer surface includes sandbox, authentication, documentation, pricing, signup flow, and 29 more developer resources.'
plans:
- name: Fyllr Plans Pricing
  plan_count: 9
  slug: fyllr-io-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 2
  name: Fyllr Rate Limits
  slug: fyllr-io-rate-limits
scopes:
- name: Fyllr Scopes
  scope_count: 1
  slug: fyllr-io-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 53.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.82
      facet: regulatory
      mean: 12.1
      score: 44.2
      weight: 0.15
    base: 48.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.34
  coverage:
    artifact_dirs: 19
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 37.2
    discoverability: 68.3
    operational_transparency: 57.1
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 44.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Fyllr Authentication
  slug: fyllr-io-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Fyllr Domain Security
  slug: fyllr-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Fyllr Vulnerability Disclosure
  slug: fyllr-io-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Fyllr Trust Center
  slug: fyllr-io-trust-center
  summary_line: HIPAA
slug: fyllr-io
tags:
- Company
- AI Phone Agents
- Voice AI
- MCP
- Telephony
- Dental
- Insurance Verification
- Webhook
- Healthcare
website: https://fyllr.io/
---
