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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Search, book, and manage parking at any Park Graph-connected lot.
  name: Parking API
  slug: parking-api
artifact_total: 7
asyncapis:
- description: ''
  name: Parkgraph Com Webhooks
  slug: parkgraph-com-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/parkgraph-com/plans/parkgraph-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/parkgraph-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/parkgraph-com/asyncapi/parkgraph-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/parkgraph-com-webhooks.yml
- group: build
  href: https://artifacts.apis.io/parkgraph-com/cli/parkgraph-com-cli.yml
  title: ''
  type: CLI
  url: cli/parkgraph-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/parkgraph-com/changelog/parkgraph-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/parkgraph-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/parkgraph-com/authentication/parkgraph-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/parkgraph-com-authentication.yml
- group: operate
  href: https://artifacts.apis.io/parkgraph-com/lifecycle/parkgraph-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/parkgraph-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/parkgraph-com/lifecycle/parkgraph-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/parkgraph-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/parkgraph-com/conformance/parkgraph-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/parkgraph-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/parkgraph-com/llms/parkgraph-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/parkgraph-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/parkgraph-com/mcp/parkgraph-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/parkgraph-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/parkgraph-com/well-known/parkgraph-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/parkgraph-com-security.txt
- group: agent
  href: https://artifacts.apis.io/parkgraph-com/well-known/parkgraph-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/parkgraph-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/parkgraph-com/hosts/parkgraph-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/parkgraph-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/parkgraph-com/packages/parkgraph-com-packages.yml
  title: ''
  type: SDKs
  url: packages/parkgraph-com-packages.yml
- group: build
  href: https://artifacts.apis.io/parkgraph-com/packages/parkgraph-com-packages.yml
  title: ''
  type: Packages
  url: packages/parkgraph-com-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://parkgraph.com/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://parkgraph.com/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://parkgraph.com/support
- group: auth
  title: ''
  type: Security
  url: https://parkgraph.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://parkgraph.com/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://parkgraph.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://parkgraph.com/press
- group: start
  title: ''
  type: Login
  url: https://parkgraph.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://parkgraph.com/resources/guides/ai-parking-management
- group: start
  title: ''
  type: DeveloperPortal
  url: https://parkgraph.com/developers
- group: company
  title: ''
  type: Blog
  url: https://parkgraph.com/resources/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://parkgraph.com/developers/api
- group: docs
  title: ''
  type: APIReference
  url: https://parkgraph.com/developers/changelog
- group: auth
  href: https://artifacts.apis.io/parkgraph-com/security/parkgraph-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/parkgraph-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/parkgraph-com/security/parkgraph-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parkgraph-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://parkgraph.com/
created: '2026-11-20'
description: Park Graph provides QR code based parking payment solutions that enable lot owners to monetize their spaces without gates or hardware. Users scan a QR sign and pay via Apple Pay, Google Pay or card, with Park Graph taking a transaction fee. The platform offers dynamic pricing, analytics dashboards, and integrations with Stripe. It serves various markets including commercial lots, churches, airports, and truck parking, aiming to turn underutilized parking into revenue streams.
image: https://parkgraph.com/films/v1/parking-without-gates-rip-out-the-gate-print-a-qr-code.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at parkgraph.com.
  name: Park Graph MCP Server
  slug: parkgraph-com-mcp-yml
modified: '2026-11-20'
name: Park Graph
nav: Providers
network: true
overview: 'Park Graph is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Parking, QR Payments, Parking Management, Contactless Payments, and Lot Owners.


  The Park Graph catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Park Graph''s developer surface includes CLI, changelog, authentication, support, pricing, documentation, engineering blog, and 24 more developer resources.'
plans:
- name: Park Graph Plans Pricing
  plan_count: 2
  slug: parkgraph-com-plans-pricing
random_paper: 4
score:
  band: developing
  composite: 52.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.8
      facet: regulatory
      mean: 19.5
      score: 31.5
      weight: 0.15
    base: 50.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.05
  coverage:
    artifact_dirs: 19
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 72.1
    discoverability: 86.7
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.1
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 31.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Park Graph Authentication
  slug: parkgraph-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Park Graph Domain Security
  slug: parkgraph-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Park Graph Vulnerability Disclosure
  slug: parkgraph-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: parkgraph-com
tags:
- Parking
- QR Payments
- Parking Management
- Contactless Payments
- Lot Owners
- Revenue Share
website: https://parkgraph.com/
---
