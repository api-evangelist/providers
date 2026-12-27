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
  - '{''url'': ''https://banked.com/'', ''status'': 301, ''note'': ''declared website redirects to https://paybyb.com/ — a different registrable domain (banked.com -> paybyb.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Account-to-account payments over open banking — create payment sessions (checkout), payouts, refunds, and webhooks. The Partner API onboards businesses on behalf of platforms. OAuth 2.0 client-credent
  name: Banked Payments API
  slug: banked-payments-api
artifact_total: 6
asyncapis:
- description: ''
  name: Banked Webhooks
  slug: banked-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/banked/security/banked-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/banked-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/banked/security/banked-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/banked-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/banked/security/banked-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/banked-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://banked.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.banked.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.banked.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.banked.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.banked.com/docs
- group: operate
  title: ''
  type: Support
  url: https://support.paybybank.com
- group: start
  title: ''
  type: Login
  url: https://console.banked.com/
- group: company
  title: ''
  type: Blog
  url: https://medium.com/@banked
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://banked.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/banked
- group: build
  title: ''
  type: Postman
  url: https://github.com/banked/postman-collections-public
- group: operate
  title: ''
  type: StatusPage
  url: https://status.banked.com/
- group: build
  href: https://artifacts.apis.io/banked/packages/banked-packages.yml
  title: ''
  type: Packages
  url: packages/banked-packages.yml
- group: build
  href: https://artifacts.apis.io/banked/packages/banked-packages.yml
  title: ''
  type: SDKs
  url: packages/banked-packages.yml
- group: agent
  href: https://artifacts.apis.io/banked/well-known/banked-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/banked-well-known.yml
- group: auth
  href: https://artifacts.apis.io/banked/well-known/banked-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/banked-security.txt
- group: agent
  href: https://artifacts.apis.io/banked/mcp/banked-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/banked-mcp.yml
- group: agent
  href: https://artifacts.apis.io/banked/llms/banked-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/banked-llms.txt
- group: auth
  href: https://artifacts.apis.io/banked/authentication/banked-authentication.yml
  title: ''
  type: Authentication
  url: authentication/banked-authentication.yml
- group: design
  href: https://artifacts.apis.io/banked/conventions/banked-conventions.yml
  title: ''
  type: Conventions
  url: conventions/banked-conventions.yml
- group: design
  href: https://artifacts.apis.io/banked/conformance/banked-conformance.yml
  title: ''
  type: Conformance
  url: conformance/banked-conformance.yml
- group: design
  href: https://artifacts.apis.io/banked/lifecycle/banked-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/banked-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/banked/lifecycle/banked-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/banked-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/banked/asyncapi/banked-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/banked-webhooks.yml
created: '2026-07-17'
description: Banked is a global account-to-account (A2A) payments network built on open banking that enables real-time pay-by-bank payments for consumers, businesses, and banks. Its API-first platform provides hosted Checkout, Payment Links and QR codes, Payouts, Refunds, Reporting, loyalty (Incentivize), and fraud protection, using bank-native biometric authentication and Strong Customer Authentication (SCA) to move money securely with minimal chargebacks. A single Payments API and Partner API integration gives merchants and platforms access across multiple markets, and Banked ships an official hosted MCP server so agents can create, search, and refund payments over OAuth 2.0.
image: https://images.prismic.io/banked/dc1e104e-b397-4f26-ba16-0b64aee7daea_page-og-2.png?auto=compress,format&w=1200&h=627
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.banked.com over HTTP; 3 tools listed.
  name: Banked MCP Server
  slug: banked
modified: '2026-07-18'
name: Banked
nav: Providers
network: true
overview: 'Banked is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Open Banking, Account-to-Account, and Pay by Bank.


  The Banked catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Banked''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, authentication, and 21 more developer resources.'
random_paper: 13
score:
  band: thin
  composite: 36.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.19
      facet: regulatory
      mean: 20.4
      score: 19.1
      weight: 0.15
    base: 36.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.24
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 46.5
    discoverability: 75.0
    operational_transparency: 42.9
  previous_composite: 36.2
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 19.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/banked/banked-2026-07-25T202342.png
security:
- kind: authentication
  name: Banked Authentication
  slug: banked-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Banked Domain Security
  slug: banked-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Banked Vulnerability Disclosure
  slug: banked-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: banked
tags:
- Company
- Payments
- Open Banking
- Account-to-Account
- Pay by Bank
- Fintech
- Payment Processing
- Payouts
website: https://banked.com/
---
