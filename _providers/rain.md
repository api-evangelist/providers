---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    event_surface_described: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
asyncapis:
- description: ''
  name: Rain Webhooks
  slug: rain-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/rain/security/rain-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rain-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rain.xyz
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.rain.xyz
- group: docs
  title: ''
  type: Documentation
  url: https://docs.rain.xyz
- group: company
  title: ''
  type: Blog
  url: https://www.rain.xyz/blog
- group: operate
  title: Rain Status
  type: StatusPage
  url: https://status.rain.xyz
- group: operate
  title: ''
  type: Support
  url: https://www.rain.xyz/contact-us
- group: start
  title: ''
  type: SignUp
  url: https://use.rain.xyz
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rain.xyz/legal-center/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rain.xyz/legal-center/legal
- group: auth
  title: Rain Trust Center
  type: TrustCenter
  url: https://trust.rain.xyz
- group: auth
  title: PCI DSS + SOC 2
  type: Compliance
  url: https://trust.rain.xyz
- group: design
  href: https://artifacts.apis.io/rain/conformance/rain-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rain-conformance.yml
- group: design
  href: https://artifacts.apis.io/rain/lifecycle/rain-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rain-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/rain/asyncapi/rain-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/rain-webhooks.yml
- group: start
  href: https://artifacts.apis.io/rain/sandbox/rain-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/rain-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/rain/llms/rain-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rain-llms.txt
- group: agent
  href: https://artifacts.apis.io/rain/well-known/rain-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rain-well-known.yml
- group: agent
  href: https://artifacts.apis.io/rain/mcp/rain-mcp.yml
  title: Rain docs MCP
  type: MCPServer
  url: mcp/rain-mcp.yml
created: '2026-07-17'
description: Rain is an enterprise stablecoin payments platform that lets companies embed digital-dollar money movement into their products through a single API. Its infrastructure spans stablecoin wallets and virtual accounts, card issuing (Rain is a Visa and Mastercard Principal Member, settling Visa card transactions daily in stablecoins across multiple blockchains), and money movement via fiat on-ramps, off-ramps, and cross-border payment orchestration. Rain abstracts the back-end complexity of making on-chain stablecoins interoperable with traditional card networks, and maintains PCI DSS and SOC 2 compliance. Customers include Western Union, Nuvei, and ether.fi. Rain has raised over $338M, including a $250M Series C led by ICONIQ and a Series B led by Sapphire Ventures.
image: https://cdn.prod.website-files.com/69af05389f32bed4dc0b35e0/6a556490090af8abcdcfcd24_rain-favicon-2026.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.rain.xyz over HTTP; 1 tool listed.
  name: Rain docs MCP
  slug: rain-docs
modified: '2026-07-20'
name: Rain
nav: Providers
network: true
overview: 'Rain is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Stablecoins, Payments, Card Issuing, Fintech, and Cross-Border Payments.


  The Rain catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Rain''s developer surface includes documentation, engineering blog, support, signup flow, sandbox, and 14 more developer resources.'
random_paper: 26
score:
  band: thin
  composite: 32.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.6
      facet: regulatory
      mean: 19.5
      score: 30.2
      weight: 0.15
    base: 31.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.7
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 14.0
    discoverability: 55.0
    operational_transparency: 21.4
  previous_composite: 32.7
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rain/rain-2026-09-02T152814.png
security:
- kind: domain-security
  name: Rain Domain Security
  slug: rain-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Rain Trust Center
  slug: rain-trust-center
  summary_line: PCI DSS, SOC 2
slug: rain
tags:
- Stablecoins
- Payments
- Card Issuing
- Fintech
- Cross-Border Payments
- Cryptocurrency
- Wallets
- Money Movement
website: https://www.rain.xyz
---
