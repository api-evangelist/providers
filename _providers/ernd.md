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
  - security
  trial: false
  try_now: true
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
    markdown_negotiation: true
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
  score: 24.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server named "ernd AI Spend" in its OAuth protected-resource metadata, served at app.ernd.ai/mcp. It is protected by OAuth 2.0 (authorization code + PKCE, with dynamic cl
  name: ernd AI Spend MCP Server
  slug: ernd-ai-spend-mcp-server
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/ernd/plans/ernd-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ernd-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/ernd/security/ernd-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/ernd-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ernd/authentication/ernd-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ernd-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ernd/scopes/ernd-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ernd-scopes.yml
- group: agent
  href: https://artifacts.apis.io/ernd/llms/ernd-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ernd-llms.txt
- group: auth
  href: https://artifacts.apis.io/ernd/well-known/ernd-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ernd-security.txt
- group: auth
  href: https://artifacts.apis.io/ernd/well-known/ernd-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ernd-app-security.txt
- group: agent
  href: https://artifacts.apis.io/ernd/well-known/ernd-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ernd-well-known.yml
- group: other
  href: https://artifacts.apis.io/ernd/hosts/ernd-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ernd-hosts.yml
- group: build
  href: https://artifacts.apis.io/ernd/integrations/ernd-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/ernd-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ernd/vendors/ernd-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ernd-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ernd/security/ernd-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ernd-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ernd/security/ernd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ernd-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ernd.ai/
- group: company
  title: ''
  type: Blog
  url: https://ernd.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ernd.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ernd.ai/terms
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/erndai/
coverage:
  checked: '2026-12-15'
  detail: ernd's only machine surface is the "ernd AI Spend" MCP server at app.ernd.ai/mcp, which answers 401 with an OAuth Bearer challenge (scopes ernd.read, ernd.actions) tied to an ernd card account, and neither ernd.ai, its llms.txt nor llms-full.txt publishes an API reference, tool list or OpenAPI/AsyncAPI/GraphQL contract.
  evidence:
  - status: 401
    url: https://app.ernd.ai/mcp
  - status: 200
    url: https://app.ernd.ai/.well-known/oauth-protected-resource
  - status: 200
    url: https://app.ernd.ai/.well-known/oauth-authorization-server
  - status: 200
    url: https://ernd.ai/llms.txt
  - status: 200
    url: https://ernd.ai/
  reason: auth-required
  state: gated
created: '2026-12-15'
description: ernd (legal entity Provenance Research Inc.) is a Y Combinator-backed fintech company that issues the ernd card, a corporate credit card for the AI stack. Cardholders earn 4% back on AI vendor spend and 1.5% on everything else, and ernd negotiates partnerships with AI providers (compute, agent and data tooling vendors) to pass perks and credits on to cardholders. Its public site also publishes a machine-readable rates file.
image: https://ernd.ai/icon-512.png
layout: provider
mcp_servers:
- description: ''
  name: ernd MCP Server
  slug: mcp
modified: '2026-12-15'
name: ernd
nav: Providers
network: true
overview: 'ernd is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Credit Cards, Corporate Cards, and Rewards.


  ernd''s developer surface includes authentication, engineering blog, and 16 more developer resources.'
plans:
- name: ernd Plans Pricing
  plan_count: 1
  slug: ernd-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: ernd Rate Limits
  slug: ernd-rate-limits
scopes:
- name: ernd Scopes
  scope_count: 2
  slug: ernd-scopes
  summary_line: 2 scopes
score:
  band: emerging
  composite: 21.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.89
      facet: regulatory
      mean: 19.5
      score: 32.1
      weight: 0.15
    base: 19.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.23
  coverage:
    artifact_dirs: 13
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.6
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 85.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 32.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ernd Authentication
  slug: ernd-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ernd Domain Security
  slug: ernd-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ernd Vulnerability Disclosure
  slug: ernd-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ernd
tags:
- Company
- Fintech
- Credit Cards
- Corporate Cards
- Rewards
- Artificial Intelligence
- Payments
website: https://ernd.ai/
---
