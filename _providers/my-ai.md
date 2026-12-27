---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
    event_surface_described: false
    idempotency: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hosted Platform-as-a-Service REST API for Me Protocol — the backend behind the embeddable rewards SDKs. Authenticates SDK integrations with an API key and brokers reward issuance, redemption, and cros
  name: Me Protocol PaaS API
  slug: me-protocol-paas-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://meprotocol.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://me-api-docs.pages.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://me-api-docs.pages.dev/
- group: start
  title: ''
  type: GettingStarted
  url: https://meprotocol.io/get-started
- group: commercial
  title: ''
  type: Pricing
  url: https://meprotocol.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://meprotocol.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Me-Protocol
- group: build
  href: https://artifacts.apis.io/my-ai/packages/my-ai-packages.yml
  title: ''
  type: Packages
  url: packages/my-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/my-ai/packages/my-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/my-ai-packages.yml
- group: design
  href: https://artifacts.apis.io/my-ai/components/my-ai-components.yml
  title: ''
  type: Components
  url: components/my-ai-components.yml
- group: auth
  href: https://artifacts.apis.io/my-ai/authentication/my-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/my-ai-authentication.yml
- group: start
  href: https://artifacts.apis.io/my-ai/sandbox/my-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/my-ai-sandbox.yml
- group: design
  href: https://artifacts.apis.io/my-ai/conventions/my-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/my-ai-conventions.yml
- group: agent
  href: https://artifacts.apis.io/my-ai/llms/my-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/my-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/my-ai/security/my-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/my-ai-domain-security.yml
created: '2026-07-17'
description: My AI Inc. is the company behind Me Protocol, a universal open rewards infrastructure that lets brands issue, redeem, and swap loyalty rewards across a decentralized cross-brand ecosystem through a single API integration. Founded in 2022 by Robert Wesley and Paul Oamen and backed by 500 Global, the protocol combines an EVM smart-contract layer (Sepolia, Hedera, Base, Polygon), a hosted Platform-as-a-Service REST API, and embeddable SDKs — an AI agent chatbot widget plus drop-in React and inline payment components — so merchants can plug frictionless open rewards into web and agent-driven storefronts for the emerging AI Agent Economy.
image: https://avatars.githubusercontent.com/u/109215693?v=4
layout: provider
modified: '2026-07-20'
name: My AI
nav: Providers
network: true
overview: 'My AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Rewards, Loyalty, Web3, and Blockchain.


  My AI''s developer surface includes documentation, getting-started guide, pricing, engineering blog, authentication, sandbox, and 9 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.16
      facet: regulatory
      mean: 19.5
      score: 5.1
      weight: 0.15
    base: 18.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.02
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 16.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 5.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/my-ai/my-ai-2026-08-07T184501.png
security:
- kind: authentication
  name: My AI Authentication
  slug: my-ai-authentication
  summary_line: apiKey/wallet · 2 schemes
- kind: domain-security
  name: My AI Domain Security
  slug: my-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: my-ai
tags:
- Company
- Rewards
- Loyalty
- Web3
- Blockchain
- SDK
- AI Agents
- Payments
- Smart Contracts
- Loyalty & Incentives
website: https://meprotocol.io
---
