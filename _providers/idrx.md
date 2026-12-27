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
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 30.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: IDRX Agentic Access
  operation_count: 13
  slug: idrx-agentic-access
  summary_line: 13 operations · 7 acting
api_count: 1
apis:
- baseURL: https://idrx.co/api
  baseurl_source: declared
  description: Onboard users and manage their bank accounts.
  name: IDRX Onboarding API
  slug: idrx-onboarding-api
- baseURL: https://idrx.co/api
  baseurl_source: declared
  description: Mint, redeem, and bridge IDRX, and query rates/fees/history.
  name: IDRX Transaction API
  slug: idrx-transaction-api
- baseURL: https://idrx.co/api
  baseurl_source: declared
  description: The IDRX API API from IDRX — 0 operation(s) for idrx api.
  name: IDRX API
  slug: idrx-idrx-api-api
artifact_total: 13
asyncapis:
- description: ''
  name: Idrx Callback Webhooks
  slug: idrx-callback-webhooks
collections:
- collection_type: open
  name: IDRX Onboarding API
  slug: open-idrx-onboarding-api
- collection_type: open
  name: IDRX Onboarding Transaction API
  slug: open-idrx-transaction-api
common:
- group: other
  href: https://artifacts.apis.io/idrx/capabilities/idrx-capability-edges.yml
  title: IDRX Business Capability Map
  type: CapabilityMap
  url: capabilities/idrx-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://idrx.co/
- group: other
  href: https://artifacts.apis.io/idrx/overlays/idrx-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/idrx-openapi-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.idrx.co
- group: docs
  title: ''
  type: Documentation
  url: https://docs.idrx.co
- group: docs
  title: ''
  type: APIReference
  url: https://docs.idrx.co/api/getting-started
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.idrx.co/api/getting-started
- group: start
  title: ''
  type: SignUp
  url: https://app.idrx.co
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.idrx.co/services/fees
- group: operate
  title: ''
  type: Support
  url: mailto:support@idrx.co
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/idrx-co
- group: other
  title: ''
  type: Whitepaper
  url: https://docs.idrx.co/introduction/idrx-whitepaper
- group: auth
  href: https://artifacts.apis.io/idrx/authentication/idrx-authentication.yml
  title: ''
  type: Authentication
  url: authentication/idrx-authentication.yml
- group: design
  href: https://artifacts.apis.io/idrx/conventions/idrx-conventions.yml
  title: ''
  type: Conventions
  url: conventions/idrx-conventions.yml
- group: design
  href: https://artifacts.apis.io/idrx/errors/idrx-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/idrx-problem-types.yml
- group: design
  href: https://artifacts.apis.io/idrx/data-model/idrx-data-model.yml
  title: ''
  type: DataModel
  url: data-model/idrx-data-model.yml
- group: design
  href: https://artifacts.apis.io/idrx/conformance/idrx-conformance.yml
  title: ''
  type: Conformance
  url: conformance/idrx-conformance.yml
- group: design
  href: https://artifacts.apis.io/idrx/lifecycle/idrx-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/idrx-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/idrx/asyncapi/idrx-callback-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/idrx-callback-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/idrx/mcp/idrx-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/idrx-mcp.yml
- group: agent
  href: https://artifacts.apis.io/idrx/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/idrx/agentic-access/idrx-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/idrx-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/idrx/security/idrx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/idrx-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/idrx/llms/idrx-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/idrx-llms.txt
created: '2026-07-17'
description: IDRX is a stablecoin pegged 1:1 to the Indonesian Rupiah (IDR), issued by a regulated Indonesian entity and available across multiple EVM chains and Solana. Its REST API lets business (organization) accounts onboard KYC-verified users, register bank accounts, and process mint (fiat IDR -> IDRX / USDT on-chain), redeem (IDRX -> fiat IDR to a bank account), and bridge (cross-chain) transactions, plus query swap rates, fees, supported bank methods, and transaction history. Requests are authenticated with an API key and an HMAC-SHA256 request signature, and settlement is confirmed via single-delivery webhooks or transaction-history polling. IDRX is a portfolio company of a16z (crypto).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/idrx.png
layout: provider
modified: '2026-09-16'
name: IDRX
nav: Providers
network: true
overview: 'IDRX publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Onboarding API, Transaction API, and 1 more. Tagged areas include Stablecoins, Cryptocurrency, Payments, Blockchain, and Fintech.


  The IDRX catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  IDRX''s developer surface includes documentation, API reference, getting-started guide, signup flow, pricing, support, authentication, and 17 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: IDRX API Rules
  rule_count: 60
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 6
  slug: idrx-rules
score:
  band: developing
  composite: 40.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 19.5
      score: 11.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.79
  coverage:
    artifact_dirs: 22
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 18.2
    contract_quality: 67.2
    developer_ergonomics: 55.2
    discoverability: 73.2
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - indonesia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 40.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: derived
    skills: derived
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/idrx/idrx-2026-07-25T222044.png
security:
- kind: authentication
  name: IDRX Authentication
  slug: idrx-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: IDRX Domain Security
  slug: idrx-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 3
skills:
- name: Mint IDRX with hosted checkout
  slug: idrx-mint
  url: https://artifacts.apis.io/idrx/skills/idrx-mint.md
- name: Onboard a user and register a bank account
  slug: idrx-onboard
  url: https://artifacts.apis.io/idrx/skills/idrx-onboard.md
- name: Redeem IDRX to a bank account
  slug: idrx-redeem
  url: https://artifacts.apis.io/idrx/skills/idrx-redeem.md
slug: idrx
tags:
- Stablecoins
- Cryptocurrency
- Payments
- Blockchain
- Fintech
- Indonesia
- Rupiah
- Web3
- On-Ramp
- Digital Currency
- Stablecoin Issuance
website: https://idrx.co/
---
