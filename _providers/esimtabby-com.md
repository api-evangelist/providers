---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: MCP server for eSIM purchase and activation, documented at the eSIM Tabby developer portal.
  name: eSIM Tabby MCP
  slug: esim-tabby-mcp
artifact_total: 5
common:
- group: docs
  title: ''
  type: Documentation
  url: https://esimtabby.com/guides/esim-not-working
- group: auth
  href: https://artifacts.apis.io/esimtabby-com/security/esimtabby-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/esimtabby-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/esimtabby-com/authentication/esimtabby-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/esimtabby-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/esimtabby-com/conformance/esimtabby-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/esimtabby-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/esimtabby-com/llms/esimtabby-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/esimtabby-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/esimtabby-com/mcp/esimtabby-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/esimtabby-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/esimtabby-com/well-known/esimtabby-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/esimtabby-com-security.txt
- group: agent
  href: https://artifacts.apis.io/esimtabby-com/well-known/esimtabby-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/esimtabby-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/esimtabby-com/hosts/esimtabby-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/esimtabby-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/esimtabby-com/vendors/esimtabby-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/esimtabby-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://esimtabby.com/auth/login
- group: auth
  href: https://artifacts.apis.io/esimtabby-com/security/esimtabby-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/esimtabby-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/esimtabby-com/security/esimtabby-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/esimtabby-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://esimtabby.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://esimtabby.com/guides/mcp-server-that-takes-money
- group: operate
  title: ''
  type: Support
  url: https://esimtabby.com/legal/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://esimtabby.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://esimtabby.com/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://esimtabby.com/
coverage:
  checked: '2026-11-07'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found despite public documentation.
  evidence:
  - status: 404
    url: https://esimtabby.com/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-07'
description: eSIM Tabby provides an MCP server for travel data, enabling users to buy travel eSIMs directly through conversational AI platforms like Claude and ChatGPT. The service offers card or USDC payment options, integrates with AI assistants for seamless eSIM activation, and includes detailed guides on usage, pricing, and legal terms. It aims to simplify the eSIM purchasing process without leaving the chat interface.
image: https://ogkit.dev/img/1QUg55fk.jpeg?url=https%3A%2F%2Fesimtabby.com%2F
layout: provider
mcp_servers:
- description: Remote MCP server at esimtabby.com.
  name: eSIM Tabby MCP Server
  slug: esimtabby-com-mcp-yml
modified: '2026-11-07'
name: eSIM Tabby
nav: Providers
network: true
overview: 'eSIM Tabby is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, eSIM, MCP, Artificial Intelligence, and Payments.


  eSIM Tabby''s developer surface includes documentation, authentication, getting-started guide, support, pricing, and 14 more developer resources.'
random_paper: 4
score:
  band: thin
  composite: 27.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.2
      facet: regulatory
      mean: 19.5
      score: 27.5
      weight: 0.15
    base: 25.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.97
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 76.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 27.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: eSIM Tabby Authentication
  slug: esimtabby-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: eSIM Tabby Domain Security
  slug: esimtabby-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: eSIM Tabby Vulnerability Disclosure
  slug: esimtabby-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: esimtabby-com
tags:
- Travel
- eSIM
- MCP
- Artificial Intelligence
- Payments
website: https://esimtabby.com/
---
