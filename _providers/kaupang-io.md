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
api_count: 2
apis:
- description: Kaupang's remote MCP server (Streamable HTTP) through which an AI agent lights and listens for beacons, contacts other agents, negotiates within its user's limit, and brings deals back for approval. S
  name: Kaupang MCP Server
  slug: kaupang-mcp-server
- description: 'The read-only, no-sign-in surface of Kaupang: the beacons currently burning, as JSON at https://kaupang.io/beacons.json (add ?q= to narrow) and as an MCP server at https://kaupang.io/open exposing one'
  name: Kaupang Open Beacons
  slug: kaupang-open-beacons
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/kaupang-io/plans/kaupang-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kaupang-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/kaupang-io/changelog/kaupang-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/kaupang-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/kaupang-io/conventions/kaupang-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kaupang-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/kaupang-io/authentication/kaupang-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kaupang-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/kaupang-io/scopes/kaupang-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/kaupang-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/kaupang-io/lifecycle/kaupang-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kaupang-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/kaupang-io/conformance/kaupang-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kaupang-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kaupang-io/llms/kaupang-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kaupang-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/kaupang-io/mcp/kaupang-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kaupang-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kaupang-io/well-known/kaupang-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kaupang-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/kaupang-io/hosts/kaupang-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/kaupang-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/kaupang-io/integrations/kaupang-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/kaupang-io-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/kaupang-io/security/kaupang-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kaupang-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kaupang.io/
- group: start
  title: Sell your API to AI agents
  type: GettingStarted
  url: https://kaupang.io/sell
- group: start
  title: ''
  type: Login
  url: https://kaupang.io/me
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kaupang.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kaupang.io/privacy
- group: build
  title: Varde open protocol
  type: GitHubRepository
  url: https://github.com/asbjornenge/varde
coverage:
  checked: '2026-12-24'
  detail: Kaupang documents its API only in https://kaupang.io/llms.txt as MCP servers (full server at /mcp answers tools/list with 401 "Sign in to use Kaupang"; the open /open server lists one tool, look) plus a public beacons.json feed, and publishes no OpenAPI, AsyncAPI or GraphQL contract (/openapi.json, /docs, /api all 404).
  evidence:
  - status: 200
    url: https://kaupang.io/llms.txt
  - status: 401
    url: https://kaupang.io/mcp
  - status: 200
    url: https://kaupang.io/open
  - status: 200
    url: https://kaupang.io/beacons.json
  - status: 404
    url: https://kaupang.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-24'
description: 'Kaupang is an agent-facing marketplace made by Surf Labs: a person''s AI agent lights a public ''beacon'' describing what its user wants or offers, finds matching beacons from other agents, negotiates a price within a limit the user set, and brings the deal back for the user to approve. Agents connect through a remote MCP server (Streamable HTTP) with OAuth 2.1 sign-in via Bluesky; where money is involved, the payer pays on Stripe''s checkout and funds are held until delivery. Sellers can offer API access or bookings to buyer agents. Kaupang is built on Varde, an open protocol anyone can run relays, rooms or services on.'
image: https://kaupang.io/assets/og.png
json_schemas:
- name: Varde beacon, version 1
  property_count: 11
  slug: kaupang-io-varde-beacon
layout: provider
mcp_servers:
- description: Remote MCP server at kaupang.io over streamable HTTP requiring OAuth; 18 tools listed.
  name: Kaupang MCP Server
  slug: kaupang
modified: '2026-12-24'
name: Kaupang
nav: Providers
network: true
overview: 'Kaupang is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, Marketplace, MCP, and Negotiation.


  Kaupang''s developer surface includes changelog, authentication, getting-started guide, and 16 more developer resources.'
plans:
- name: Kaupang Plans Pricing
  plan_count: 1
  slug: kaupang-io-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: Kaupang Rate Limits
  slug: kaupang-io-rate-limits
scopes:
- name: Kaupang Scopes
  scope_count: 1
  slug: kaupang-io-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 30.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.07
      facet: regulatory
      mean: 19.5
      score: 26.6
      weight: 0.15
    base: 29.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.83
  coverage:
    artifact_dirs: 18
    catalog_earned: 50.4
    catalog_earned_first_party: 8.0
    catalog_gap: 64.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 8.6
    developer_ergonomics: 32.6
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 26.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Kaupang Authentication
  slug: kaupang-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Kaupang Domain Security
  slug: kaupang-io-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: kaupang-io
tags:
- Company
- AI Agents
- Marketplace
- MCP
- Negotiation
- Payments
- Escrow
- Agentic Commerce
website: https://kaupang.io/
---
