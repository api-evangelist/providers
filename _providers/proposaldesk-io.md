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
- description: 'Remote MCP server (Streamable HTTP) that lets an AI app work in a ProposalDesk account: look up proposals, clients, contracts, invoices, payments and catalog; create and edit clients, draft proposals,'
  name: ProposalDesk MCP Server
  slug: proposaldesk-mcp-server
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/proposaldesk-io/rate-limits/proposaldesk-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/proposaldesk-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/proposaldesk-io/plans/proposaldesk-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/proposaldesk-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/proposaldesk-io/conventions/proposaldesk-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/proposaldesk-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://proposaldesk.io/terms.html
- group: auth
  href: https://artifacts.apis.io/proposaldesk-io/authentication/proposaldesk-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/proposaldesk-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/proposaldesk-io/scopes/proposaldesk-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/proposaldesk-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/proposaldesk-io/lifecycle/proposaldesk-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/proposaldesk-io-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/proposaldesk-io/well-known/proposaldesk-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/proposaldesk-io-security.txt
- group: agent
  href: https://artifacts.apis.io/proposaldesk-io/well-known/proposaldesk-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/proposaldesk-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/proposaldesk-io/hosts/proposaldesk-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/proposaldesk-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/proposaldesk-io/integrations/proposaldesk-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/proposaldesk-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/proposaldesk-io/vendors/proposaldesk-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/proposaldesk-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/proposaldesk-io/security/proposaldesk-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/proposaldesk-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/proposaldesk-io/security/proposaldesk-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/proposaldesk-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://proposaldesk.io/
- group: docs
  title: ''
  type: Documentation
  url: https://proposaldesk.io/connect-ai
- group: docs
  title: ''
  type: Documentation
  url: https://proposaldesk.io/guides/
- group: commercial
  title: ''
  type: Pricing
  url: https://proposaldesk.io/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.proposaldesk.io/signup
- group: start
  title: ''
  type: Login
  url: https://app.proposaldesk.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://proposaldesk.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://proposaldesk.io/privacy
- group: operate
  title: ''
  type: Support
  url: mailto:support@proposaldesk.io
- group: other
  title: ''
  type: Subprocessors
  url: https://proposaldesk.io/subprocessors
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://proposaldesk.io/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://proposaldesk.io/subprocessors
- group: operate
  title: ''
  type: IncidentNotification
  url: https://proposaldesk.io/privacy
- group: other
  title: ''
  type: ExitAssistance
  url: https://proposaldesk.io/
created: '2026-12-25'
description: ProposalDesk is proposal, contract and invoicing software for agencies, consultants and freelancers, a product of MyMoney LLC (Florida, USA). A service provider sends one link where the client switches proposal modules on and off, approves, signs the contract online and, in Brazil, pays by Pix, boleto or card through the provider's own Asaas account. Its programmatic surface is a remote MCP server (Streamable HTTP, OAuth 2.0 with PKCE and dynamic client registration) listed in the official MCP registry, which lets AI apps such as Claude, ChatGPT and Grok look up proposals, clients, contracts and invoices, edit drafts, and send to clients only after a preview and an explicit confirmation.
image: https://app.proposaldesk.io/logo-512.png
layout: provider
mcp_servers:
- description: Work on ProposalDesk proposals, clients, contracts and invoices; sends only after your yes.
  name: ProposalDesk MCP Server
  slug: io-proposaldesk-proposaldesk
modified: '2026-12-25'
name: ProposalDesk
nav: Providers
network: true
overview: 'ProposalDesk is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Proposals, Contracts, Invoicing, and Freelancers.


  ProposalDesk''s developer surface includes authentication, documentation, pricing, signup flow, support, and 23 more developer resources.'
plans:
- name: ProposalDesk Plans Pricing
  plan_count: 2
  slug: proposaldesk-io-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 1
  name: ProposalDesk Rate Limits
  slug: proposaldesk-io-rate-limits
scopes:
- name: ProposalDesk Scopes
  scope_count: 2
  slug: proposaldesk-io-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 33.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.02
      facet: regulatory
      mean: 15.1
      score: 55.2
      weight: 0.15
    base: 27.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.32
  coverage:
    artifact_dirs: 13
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 78.3
    operational_transparency: 28.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 55.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ProposalDesk Authentication
  slug: proposaldesk-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ProposalDesk Domain Security
  slug: proposaldesk-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ProposalDesk Vulnerability Disclosure
  slug: proposaldesk-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: proposaldesk-io
tags:
- Company
- Proposals
- Contracts
- Invoicing
- Freelancers
- Agencies
- MCP
- AI Connectors
website: https://proposaldesk.io/
---
