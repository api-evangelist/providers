---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: near-conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: RailFi provides payout plan creation and management via its platform.
  name: RailFi Payout Plans API
  slug: railfi-payout-plans-api
artifact_total: 4
common:
- group: auth
  title: ''
  type: Security
  url: https://railfi.xyz/security
- group: other
  href: https://artifacts.apis.io/railfi-xyz/a2a/railfi-xyz-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/railfi-xyz-a2a.yml
- group: agent
  href: https://artifacts.apis.io/railfi-xyz/mcp/railfi-xyz-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/railfi-xyz-mcp.yml
- group: auth
  href: https://artifacts.apis.io/railfi-xyz/well-known/railfi-xyz-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/railfi-xyz-security.txt
- group: agent
  href: https://artifacts.apis.io/railfi-xyz/well-known/railfi-xyz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/railfi-xyz-well-known.yml
- group: other
  href: https://artifacts.apis.io/railfi-xyz/hosts/railfi-xyz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/railfi-xyz-hosts.yml
- group: other
  href: https://artifacts.apis.io/railfi-xyz/vendors/railfi-xyz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/railfi-xyz-vendors.yml
- group: auth
  href: https://artifacts.apis.io/railfi-xyz/security/railfi-xyz-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/railfi-xyz-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/railfi-xyz/security/railfi-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/railfi-xyz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://railfi.xyz/
- group: docs
  title: ''
  type: Documentation
  url: https://railfi.xyz/plans
- group: docs
  title: ''
  type: APIReference
  url: https://railfi.xyz/security
- group: start
  title: ''
  type: GettingStarted
  url: https://railfi.xyz/plans
- group: operate
  title: ''
  type: Support
  url: https://railfi.xyz/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://railfi.xyz/plans
- group: commercial
  title: ''
  type: TermsOfService
  url: https://railfi.xyz/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://railfi.xyz/privacy
coverage:
  checked: '2026-11-22'
  detail: The API documentation pages are rendered via JavaScript and no machine‑readable OpenAPI spec is available.
  evidence:
  - status: 200
    url: https://railfi.xyz/plans
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-22'
description: RailFi provides non-custodial stablecoin payment solutions, allowing businesses to create payout plans and payment links that let customers pay in USDC or USDT directly to the business’s wallet. The platform offers features such as batch payroll, invoice reconciliation, gas analytics, and tax-report preparation, all while ensuring the company never holds private keys or funds. RailFi is built for developers and enterprises seeking secure, on‑chain payment workflows without custodial risk.
image: https://railfi.xyz/opengraph-image?7fee9749210e0a3e
layout: provider
mcp_servers:
- description: Remote MCP server at railfi.xyz.
  name: RailFi MCP Server
  slug: railfi-xyz-mcp-yml
modified: '2026-11-22'
name: RailFi
nav: Providers
network: true
overview: 'RailFi is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Payments, Stablecoins, and Non-custodial.


  RailFi''s developer surface includes documentation, API reference, getting-started guide, support, pricing, and 12 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 19.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.22
      facet: regulatory
      mean: 19.5
      score: 21.0
      weight: 0.15
    base: 19.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.25
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 61.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 21.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RailFi Domain Security
  slug: railfi-xyz-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: RailFi Vulnerability Disclosure
  slug: railfi-xyz-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: railfi-xyz
tags:
- Fintech
- Payments
- Stablecoins
- Non-custodial
website: https://railfi.xyz/
---
