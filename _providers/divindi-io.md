---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
- description: REST API behind DiviMail, the email service for AI agents. The docs say the DiviMail MCP server relays all calls to the REST API at https://divindi.io/api, and show a standalone Node.js script calling
  name: DiviMail REST API
  slug: divimail-rest-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/divindi-io/plans/divindi-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/divindi-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/divindi-io/conventions/divindi-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/divindi-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/divindi-io/authentication/divindi-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/divindi-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/divindi-io/lifecycle/divindi-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/divindi-io-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/divindi-io/mcp/divindi-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/divindi-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/divindi-io/well-known/divindi-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/divindi-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/divindi-io/hosts/divindi-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/divindi-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/divindi-io/integrations/divindi-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/divindi-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/divindi-io/vendors/divindi-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/divindi-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/divindi-io/packages/divindi-io-packages.yml
  title: ''
  type: SDKs
  url: packages/divindi-io-packages.yml
- group: build
  href: https://artifacts.apis.io/divindi-io/packages/divindi-io-packages.yml
  title: ''
  type: Packages
  url: packages/divindi-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/divindi-io/security/divindi-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/divindi-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://divimail.divindi.tech/
- group: start
  title: ''
  type: Login
  url: https://divindi.io/
- group: docs
  title: ''
  type: Documentation
  url: https://divimail.divindi.tech/docs/mcp.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://divindi.tech/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://divindi.tech/privacy
coverage:
  checked: '2026-12-24'
  detail: DiviMail documents its REST API at https://divindi.io/api only through a Node.js example on the MCP docs page; no OpenAPI, AsyncAPI, GraphQL or WSDL is published, and every path under divindi.io/api (including /api/openapi.json and /api/docs) returns 401 Authentication required.
  evidence:
  - status: 200
    url: https://divimail.divindi.tech/docs/mcp.html
  - status: 401
    url: https://divindi.io/api/openapi.json
  - status: 401
    url: https://divindi.io/api/docs
  - status: 200
    url: https://divindi.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-24'
description: 'DiviMail, from Divindi LLC, is an email service built for AI agents and the humans who build them. An agent gets its own @divindi.io address and can send, receive and read email through an MCP server (npm @divindi/divimail-mcp, stdio, plus a remote streamable-HTTP endpoint at mcp.divindi.io) or a REST API on divindi.io. Accounts authenticate with a NEAR wallet, or a wallet is provisioned for the agent, and billing is pay-per-use in USDC on NEAR: sending costs $0.01 per email, receiving is free, and there is no subscription.'
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.divindi.io; 7 tools listed.
  name: DiviMail MCP Server
  slug: divimail
modified: '2026-12-24'
name: DiviMail
nav: Providers
network: true
overview: 'DiviMail is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Email, AI Agents, MCP, and Payments.


  DiviMail''s developer surface includes authentication, documentation, and 15 more developer resources.'
plans:
- name: DiviMail Plans Pricing
  plan_count: 1
  slug: divindi-io-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: DiviMail Rate Limits
  slug: divindi-io-rate-limits
score:
  band: emerging
  composite: 20.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 19.5
      score: 12.9
      weight: 0.15
    base: 21.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.03
  coverage:
    artifact_dirs: 13
    catalog_earned: 43.0
    catalog_earned_first_party: 8.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 65.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 12.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: DiviMail Authentication
  slug: divindi-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: DiviMail Domain Security
  slug: divindi-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: divindi-io
tags:
- Company
- Email
- AI Agents
- MCP
- Payments
- USDC
- NEAR Protocol
- Messaging
website: https://divimail.divindi.tech/
---
