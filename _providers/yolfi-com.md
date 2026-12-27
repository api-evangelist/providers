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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
  score: 40.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Address Issuer Service for Crypto Payment Platform. Generates deterministic vault addresses for receiving payments using ERC-4337 Account Abstraction.
  name: Invoice Vault API
  slug: invoice-vault-api
artifact_total: 4
asyncapis:
- description: ''
  name: Yolfi Com Webhooks
  slug: yolfi-com-webhooks
common:
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.yolfi.com/en/checkout/quickstart
- group: design
  href: https://artifacts.apis.io/yolfi-com/asyncapi/yolfi-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/yolfi-com-webhooks.yml
- group: build
  href: https://artifacts.apis.io/yolfi-com/cli/yolfi-com-cli.yml
  title: ''
  type: CLI
  url: cli/yolfi-com-cli.yml
- group: design
  href: https://artifacts.apis.io/yolfi-com/conventions/yolfi-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/yolfi-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/yolfi-com/conventions/yolfi-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/yolfi-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/yolfi-com/authentication/yolfi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/yolfi-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/yolfi-com/llms/yolfi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/yolfi-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/yolfi-com/well-known/yolfi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/yolfi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/yolfi-com/hosts/yolfi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/yolfi-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/yolfi-com/security/yolfi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yolfi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://yolfi.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://yolfi.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.yolfi.com/en
- group: docs
  title: ''
  type: APIReference
  url: https://docs.yolfi.com/en
- group: operate
  title: ''
  type: Support
  url: https://yolfi.com/faq
- group: company
  title: ''
  type: Blog
  url: https://yolfi.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://yolfi.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://yolfi.com/terms
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.yolfi.com/mcp
  - status: 200
    url: https://yolfi.com/
  reason: partner-login
  state: gated
created: '2026-11-28'
description: Yolfi provides a non‑custodial crypto payment service that enables merchants to accept cryptocurrency payments via paylinks, subscription plans, and payment buttons. The platform supports major blockchain networks including Bitcoin, Ethereum, BNB Chain, Solana, Tron, Arbitrum, Polygon and Base, charging a flat 1% fee with no KYC requirements. It offers developer APIs, webhooks, and AI‑agent integrations for automated checkout flows.
image: https://yolfi.com/meta.png?v=3
layout: provider
modified: '2026-11-28'
name: Yolfi
nav: Providers
network: true
overview: 'Yolfi is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cryptocurrency, Payments, Non-custodial, and Software-as-a-Service.


  The Yolfi catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Yolfi''s developer surface includes getting-started guide, CLI, authentication, documentation, API reference, support, engineering blog, and 11 more developer resources.'
random_paper: 31
score:
  band: thin
  composite: 32.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 19.5
      score: 14.9
      weight: 0.15
    base: 33.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.83
  coverage:
    artifact_dirs: 13
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 65.1
    discoverability: 64.3
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 14.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Yolfi Authentication
  slug: yolfi-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Yolfi Domain Security
  slug: yolfi-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: yolfi-com
tags:
- Cryptocurrency
- Payments
- Non-custodial
- Software-as-a-Service
website: https://yolfi.com/
---
