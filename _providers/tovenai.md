---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server on the Toven AI compliance platform. It is protected by OAuth 2.0 (authorization code with PKCE, dynamic client registration, scope mcp:tools) advertised through R
  name: Toven AI Compliance Platform MCP Server
  slug: compliance-platform-mcp
artifact_total: 8
common:
- group: auth
  href: https://artifacts.apis.io/tovenai/security/tovenai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tovenai-trust-center.yml
- group: design
  href: https://artifacts.apis.io/tovenai/conformance/tovenai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tovenai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tovenai/well-known/tovenai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tovenai-well-known.yml
- group: other
  href: https://artifacts.apis.io/tovenai/hosts/tovenai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tovenai-hosts.yml
- group: build
  href: https://artifacts.apis.io/tovenai/integrations/tovenai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/tovenai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/tovenai/vendors/tovenai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tovenai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tovenai/security/tovenai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tovenai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://toven.ai
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://toven.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://toven.ai/terms
- group: other
  title: ''
  type: Subprocessors
  url: https://toven.ai/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://toven.ai/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://toven.ai/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://toven.ai/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://compliance.toven.ai/mcp
  - status: 200
    url: https://toven.ai
  reason: partner-login
  state: gated
created: '2026-12-24'
description: Toven AI (TovenAI, a trading name of Meridien Inc., New York) builds AI agents for compliance teams at institutional brokerages. Its agents read from the chat, voice, surveillance and archiving systems a trading desk already runs (Bloomberg, ICE Chat, Symphony, Microsoft Teams and Exchange, Global Relay, NICE Actimize, Nasdaq SMARTS, Refinitiv) and do the first pass on trade reconstruction, eComms surveillance, horizon scanning, trade monitoring and research publication review against FINRA rules, escalating only cases that need human judgment with a cited audit trail. The compliance platform exposes an OAuth-protected remote MCP server for customer firms; there is no public API documentation. Backed by Y Combinator.
image: https://toven.ai/assets/toven-logo-green-bg.svg
layout: provider
mcp_servers:
- description: Remote MCP server at compliance.toven.ai over streamable HTTP requiring OAuth.
  name: Toven AI compliance platform MCP server
  slug: toven-ai-compliance-platform-mcp-server
modified: '2026-12-24'
name: Toven AI
nav: Providers
network: true
overview: Toven AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Compliance, RegTech, Financial Services, and Trade Surveillance.
plans:
- name: Toven AI Plans Pricing
  plan_count: 0
  slug: tovenai-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: Toven AI Rate Limits
  slug: tovenai-rate-limits
scopes:
- name: Toven AI Scopes
  scope_count: 1
  slug: tovenai-scopes
  summary_line: 1 scope
score:
  band: emerging
  composite: 20.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.82
      facet: regulatory
      mean: 15.1
      score: 47.2
      weight: 0.15
    base: 16.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.83
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 68.3
    operational_transparency: 0.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 47.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Toven AI Authentication
  slug: tovenai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Toven AI Domain Security
  slug: tovenai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Toven AI Trust Center
  slug: tovenai-trust-center
  summary_line: trust center published
slug: tovenai
tags:
- Company
- Compliance
- RegTech
- Financial Services
- Trade Surveillance
- Artificial Intelligence
- AI Agents
- MCP
website: https://toven.ai
---
