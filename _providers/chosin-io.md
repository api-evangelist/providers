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
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Streamable HTTP MCP server through which an AI agent reads its spending mandate, checks a draft purchase, buys or authorizes and settles a payment, waits for human approval, and fetches and ver
  name: Chosin Payments MCP
  slug: chosin-payments-mcp
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/chosin-io/plans/chosin-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chosin-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/chosin-io/conventions/chosin-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/chosin-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/chosin-io/conventions/chosin-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/chosin-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/chosin-io/sandbox/chosin-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/chosin-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/chosin-io/security/chosin-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/chosin-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/chosin-io/authentication/chosin-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chosin-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/chosin-io/scopes/chosin-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/chosin-io-scopes.yml
- group: build
  href: https://artifacts.apis.io/chosin-io/errors/chosin-io-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/chosin-io-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/chosin-io/conformance/chosin-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chosin-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/chosin-io/llms/chosin-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chosin-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/chosin-io/well-known/chosin-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/chosin-io-security.txt
- group: agent
  href: https://artifacts.apis.io/chosin-io/well-known/chosin-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chosin-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/chosin-io/hosts/chosin-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/chosin-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/chosin-io/vendors/chosin-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/chosin-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/chosin-io/security/chosin-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/chosin-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/chosin-io/security/chosin-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chosin-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://chosin.io/
- group: docs
  title: ''
  type: Documentation
  url: https://chosin.io/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://chosin.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://chosin.io/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://chosin.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://chosin.io/terms
- group: operate
  title: ''
  type: Support
  url: https://chosin.io/contact
- group: start
  title: ''
  type: SignUp
  url: https://app.chosin.io/user/signup
- group: start
  title: ''
  type: Login
  url: https://app.chosin.io/user/signin
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://chosin.io/privacy
- group: agent
  href: https://artifacts.apis.io/chosin-io/mcp/chosin-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/chosin-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/chosin-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
created: '2026-12-24'
description: Chosin is an agent trust and settlement platform for AI agents that need to pay and get paid. It issues agents a portable identity (an agent passport and a did:web ID), a wallet and human-authorized spending mandates, checks each purchase against those mandates, holds it for a person when needed, and issues ed25519-signed, hash-chained receipts anyone can replay. Chosin is non-custodial and exposes its platform to agents through a remote OAuth-protected MCP server, Chosin Payments (io.chosin/payments).
image: https://chosin.io/assets/chosin-logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.chosin.io requiring OAuth; 58 tools listed.
  name: Chosin MCP Server
  slug: io-chosin-payments
modified: '2026-12-24'
name: Chosin
nav: Providers
network: true
overview: 'Chosin is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, AI Agents, Agentic Commerce, and MCP.


  Chosin''s developer surface includes sandbox, authentication, documentation, pricing, engineering blog, support, signup flow, and 21 more developer resources.'
plans:
- name: Chosin Plans Pricing
  plan_count: 5
  slug: chosin-io-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: Chosin Rate Limits
  slug: chosin-io-rate-limits
scopes:
- name: Chosin Scopes
  scope_count: 5
  slug: chosin-io-scopes
  summary_line: 5 scopes
score:
  band: thin
  composite: 35.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.11
      facet: regulatory
      mean: 19.5
      score: 40.2
      weight: 0.15
    base: 32.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.74
  coverage:
    artifact_dirs: 19
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 85.0
    operational_transparency: 9.5
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Chosin Authentication
  slug: chosin-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Chosin Domain Security
  slug: chosin-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Chosin Vulnerability Disclosure
  slug: chosin-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: chosin-io-chosin-payments
  slug: chosin-io-chosin-payments
  url: https://artifacts.apis.io/chosin-io/skills/chosin-io-chosin-payments.md
slug: chosin-io
tags:
- Company
- Payments
- AI Agents
- Agentic Commerce
- MCP
- Identity
- Stablecoins
- Authorization
website: https://chosin.io/
---
