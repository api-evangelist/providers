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
    error_semantics: documented
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 25.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Enterprise API for partner organisations covering fiat<>crypto trading on India INR rails (deposits via Cards/UPI/NEFT/IMPS/RTGS), automated KYC verification (Aadhar/PAN/VoterID/Passport), crypto<>cry
  name: Vauld Enterprise API
  slug: vauld-enterprise-api
artifact_total: 4
asyncapis:
- description: ''
  name: Vauld Webhooks
  slug: vauld-webhooks
common:
- group: company
  title: ''
  type: Blog
  url: https://www.vauld.com/news/
- group: auth
  href: https://artifacts.apis.io/vauld/security/vauld-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vauld-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vauld.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.vauld.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.vauld.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.vauld.com/
- group: operate
  title: ''
  type: Support
  url: https://support.vauld.com/en/
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.vauld.com/en/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Vauld
- group: commercial
  title: ''
  type: Pricing
  url: https://vauld.com/fees
- group: auth
  href: https://artifacts.apis.io/vauld/authentication/vauld-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vauld-authentication.yml
- group: design
  href: https://artifacts.apis.io/vauld/conventions/vauld-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vauld-conventions.yml
- group: design
  href: https://artifacts.apis.io/vauld/asyncapi/vauld-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/vauld-webhooks.yml
- group: start
  href: https://artifacts.apis.io/vauld/sandbox/vauld-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/vauld-sandbox.yml
- group: design
  href: https://artifacts.apis.io/vauld/errors/vauld-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vauld-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vauld/components/vauld-components.yml
  title: ''
  type: Components
  url: components/vauld-components.yml
- group: design
  href: https://artifacts.apis.io/vauld/conformance/vauld-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vauld-conformance.yml
- group: design
  href: https://artifacts.apis.io/vauld/lifecycle/vauld-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/vauld-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/vauld/llms/vauld-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vauld-llms.txt
created: '2026-07-17'
description: Vauld (formerly Bank of Hodlers) is a crypto asset management platform founded in India and headquartered in Singapore, backed by Peter Thiel's Valar Ventures, Pantera Capital, and Coinbase Ventures. Its Enterprise API exposes wallets, INR fiat rails, KYC verification, crypto swaps, borrowing, and lending to partner organisations, authenticated with HMAC-SHA256 request signing. Vauld suspended customer withdrawals in July 2022 and entered creditor-protection restructuring in Singapore; the API documentation remains published and the platform API still responds, though the documented testnet hosts no longer resolve.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vauld.png
layout: provider
modified: '2026-10-06'
name: Vauld
nav: Providers
network: true
overview: 'Vauld is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Lending, Borrowing, and Trading.


  The Vauld catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Vauld''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, pricing, authentication, and 12 more developer resources.'
random_paper: 20
score:
  band: thin
  composite: 27.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 19.5
      score: 11.4
      weight: 0.15
    base: 29.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.93
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 53.5
    discoverability: 66.1
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
    - southeast-asia
  previous_composite: 27.9
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 11.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vauld/vauld-2026-09-02T165505.png
security:
- kind: authentication
  name: Vauld Authentication
  slug: vauld-authentication
  summary_line: hmac · 1 scheme
- kind: domain-security
  name: Vauld Domain Security
  slug: vauld-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vauld
tags:
- Company
- Cryptocurrency
- Lending
- Borrowing
- Trading
- Wallets
- KYC
- Fintech
- India
- Singapore
website: https://www.vauld.com/
---
