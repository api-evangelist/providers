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
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Remote MCP server (Streamable HTTP) for account holders'' AI agents: account and KYC status, card plans, card issuance, USDT top-up addresses and quotes, payment links, deposits and transactions, freez'
  name: GuaraPay MCP Server
  slug: guarapay-mcp-server
- description: 'MCP server for businesses that issue cards to their own users through Guarapay: balance and funding, products, card issuance, card limits, blocking and unblocking, transactions, balance history, and a'
  name: GuaraPay Partner MCP Server
  slug: guarapay-partner-mcp-server
artifact_total: 9
common:
- group: build
  href: https://artifacts.apis.io/guarapay-io/integrations/guarapay-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/guarapay-io-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/guarapay-io/rate-limits/guarapay-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/guarapay-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/guarapay-io/plans/guarapay-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/guarapay-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/guarapay-io/conventions/guarapay-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/guarapay-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/guarapay-io/security/guarapay-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/guarapay-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/guarapay-io/scopes/guarapay-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/guarapay-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/guarapay-io/lifecycle/guarapay-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/guarapay-io-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/guarapay-io/errors/guarapay-io-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/guarapay-io-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/guarapay-io/errors/guarapay-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/guarapay-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/guarapay-io/conformance/guarapay-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/guarapay-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/guarapay-io/llms/guarapay-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/guarapay-io-llms.txt
- group: other
  href: https://artifacts.apis.io/guarapay-io/a2a/guarapay-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/guarapay-io-a2a.yml
- group: auth
  href: https://artifacts.apis.io/guarapay-io/well-known/guarapay-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/guarapay-io-security.txt
- group: agent
  href: https://artifacts.apis.io/guarapay-io/well-known/guarapay-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/guarapay-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/guarapay-io/hosts/guarapay-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/guarapay-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/guarapay-io/vendors/guarapay-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/guarapay-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/guarapay-io/security/guarapay-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/guarapay-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/guarapay-io/security/guarapay-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/guarapay-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://guarapay.io/
- group: docs
  title: ''
  type: Documentation
  url: https://guarapay.io/auth.md
- group: start
  title: ''
  type: GettingStarted
  url: https://help.guarapay.io/en/getting-started/how-to-start-using-guarapay/
- group: operate
  title: ''
  type: Support
  url: https://help.guarapay.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/guarapay-ai
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/guarapay-ai/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://guarapay.io/en/fees-and-limits/
- group: start
  title: ''
  type: Login
  url: https://app.guarapay.io/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://guarapay.io/en/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://guarapay.io/en/privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://guarapay.io/status/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://guarapay.io/en/privacy/
- group: learn
  title: ''
  type: DecisionRecourse
  url: https://guarapay.io/en/privacy/
created: '2026-12-25'
description: 'GuaraPay (Guarapay, operated by Guarabank, a Hong Kong company) issues virtual Mastercard cards in US dollars, topped up with USDT (TRC-20) or a bank card, for paying subscriptions, AI tools, software and international stores that bill in dollars. Its agent surface is a remote MCP server (Streamable HTTP, OAuth 2.1 with PKCE) through which an AI agent works in one person''s account with the access they granted: it issues cards, hands over top-up addresses and payment links, and pays with cards in AI agent mode that stay frozen between purchases and spend only within the holder''s limits. Businesses issuing cards to their own users connect a separate partner MCP server.'
image: https://guarapay.io/og/og-en.png
layout: provider
mcp_servers:
- description: 'Remote MCP server (Streamable HTTP) through which an AI agent works in one person''s Guarapay account with access the holder granted: issues virtual dollar Mastercard cards, hands over USDT top-up addr'
  name: GuaraPay MCP server
  slug: guarapay-mcp-server
modified: '2026-12-25'
name: GuaraPay
nav: Providers
network: true
overview: 'GuaraPay is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Virtual Cards, Cards, and Stablecoins.


  GuaraPay''s developer surface includes documentation, getting-started guide, support, pricing, and 27 more developer resources.'
plans:
- name: GuaraPay Plans Pricing
  plan_count: 2
  slug: guarapay-io-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 3
  name: GuaraPay Rate Limits
  slug: guarapay-io-rate-limits
scopes:
- name: GuaraPay Scopes
  scope_count: 1
  slug: guarapay-io-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 39.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.26
      facet: regulatory
      mean: 19.5
      score: 41.2
      weight: 0.15
    base: 36.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.44
  coverage:
    artifact_dirs: 17
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 85.0
    operational_transparency: 57.1
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 41.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: GuaraPay Authentication
  slug: guarapay-io-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: GuaraPay Domain Security
  slug: guarapay-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: GuaraPay Vulnerability Disclosure
  slug: guarapay-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: guarapay-io
tags:
- Company
- Payments
- Virtual Cards
- Cards
- Stablecoins
- Cryptocurrency
- MCP
- AI Agents
- Agentic Payments
- Fintech
website: https://guarapay.io/
---
